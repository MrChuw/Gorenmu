from __future__ import annotations

import datetime
import random
from dataclasses import dataclass, field
from itertools import combinations
from typing import TYPE_CHECKING

from bot.cogs.lottery.data.tools import MAXIMUM_SIMPLE, bet_lock
from bot.ext import commands, routine
from bot.models import Lottery, LotteryBank, Reminder, User

from .translations import Translations

if TYPE_CHECKING:
    from bot.bot import Gorenmu
    from bot.cogs.lottery.commands.translations import Routine

# Prize pool percentage allocation per hit category (3..6 hits).
# Unclaimed category pots carry over (accumulate) into the next draw's bank pool.
HIT_PERCENTAGES: dict[int, int] = {3: 10, 4: 20, 5: 30, 6: 40}


@dataclass
class Winner:
    """One user's aggregated gains across all of their winning cards."""

    user: User
    tickets: list[Lottery] = field(default_factory=list)
    gain: int = 0


def calculate_cards(numbers: list[int]) -> list[tuple[int, ...]]:
    """The 6-number cards a bet is split into (bets up to 6 numbers are one card)."""
    if len(numbers) <= MAXIMUM_SIMPLE:
        return [tuple(numbers)]
    return list(combinations(numbers, MAXIMUM_SIMPLE))


def calculate_hits(card: tuple[int, ...], drawn_numbers: set[int]) -> int:
    """How many numbers of one card were drawn (old calculate_hits)."""
    return len(set(card) & drawn_numbers)


async def draw_flow(bot: Gorenmu, translations: Routine) -> None:
    """The weekly draw: computes the results and pays the winners (old saturday_routine)."""
    bot.log.info("Lottery routine has started.")
    bank = await LotteryBank.filter(closed=False, accumulated=True).first()
    if bank is None:
        bank = await LotteryBank.create()
    pool = bank.quantity + bank.accumulated_quantity
    await draw_results(bot, translations, bank, pool)


async def draw_results(
    bot: Gorenmu, translations: Routine, bank: LotteryBank, pool: int
) -> tuple[dict[str, Winner], list[int]]:
    """Draws the numbers, closes every ticket and pays the winners.

    Each hit category (3, 4, 5, 6) receives a fixed percentage of the pool
    (10%, 20%, 30%, 40% respectively). Within each category, the pot is split
    equally among all winning cards. Unclaimed tier pots roll over into the next
    draw's bank pool. Holds bet_lock, so bets are refused meanwhile.
    Winners receive a reminder with their gain and ticket IDs. Returns the
    winners by user name and the sorted drawn numbers.
    """
    async with bet_lock:
        winners: dict[str, Winner] = {}
        numbers = list(range(1, 61))
        random.shuffle(numbers)
        drawn: set[int] = set(random.sample(numbers, 6))

        tickets: list[Lottery] = await Lottery.filter(draw=bank).all().prefetch_related("user", "user__cookies")

        # Group winning cards by their hit count (3, 4, 5, 6)
        category_winners: dict[int, list[tuple[Lottery, int]]] = {3: [], 4: [], 5: [], 6: []}
        now = datetime.datetime.now(datetime.UTC)

        unclaimed_pool = 0
        cat_gains: list[tuple[Lottery, int]] = []

        for ticket in tickets:
            ticket.draw_sorted_numbers = ticket.draw_sorted_numbers or []
            for card in calculate_cards(ticket.numbers or []):
                hits = calculate_hits(card, drawn)
                ticket.draw_sorted_numbers.append(sorted(set(card) & drawn))
                if hits >= 3:
                    category_winners[hits].append((ticket, hits))
                elif hits in (1, 2):
                    consolation_gain = 1 if hits == 1 else 2
                    ticket.earned += consolation_gain
                    cat_gains.append((ticket, consolation_gain))

        for hits, hits_scored in category_winners.items():
            tier_pool = int(pool * HIT_PERCENTAGES[hits] / 100)
            if not hits_scored:
                unclaimed_pool += tier_pool
                continue
            share = tier_pool // len(hits_scored)
            remainder = tier_pool % len(hits_scored)
            for idx, (ticket, _) in enumerate(hits_scored):
                gain = share + (1 if idx < remainder else 0)
                if gain > 0:
                    cat_gains.append((ticket, gain))

        for ticket, gain in cat_gains:
            winner = winners.get(ticket.user.name)
            if winner is None:
                winners[ticket.user.name] = Winner(user=ticket.user, tickets=[ticket], gain=gain)
            else:
                winner.gain += gain
                winner.tickets.append(ticket)
            ticket.earned += gain

        for ticket in tickets:
            ticket.closed = True
            ticket.closed_in = now

        bot_user = await User.get_or_none(id=int(bot.bot_id))
        if bot_user is None:
            bot_user = await User.create(id=int(bot.bot_id), name=str(bot.bot_id))

        for winner in winners.values():
            ids = ", ".join(str(ticket.id) for ticket in winner.tickets)
            message = translations.remind_message(gain=winner.gain, ids=ids, lang=winner.user.language or "en")
            await Reminder.create(from_user=bot_user, to_user=winner.user, content=message)
            if winner.user.cookies:
                await winner.user.cookies[0].lottery_update(winner.gain)

        bank.closed = True
        bank.closed_in = now
        bank.drawn_numbers = sorted(drawn)
        await bank.save()

        # Unclaimed pots from categories with no winners roll over.
        await LotteryBank.create(accumulated_quantity=unclaimed_pool)

        for ticket in tickets:
            await ticket.save()

        return winners, sorted(drawn)

        return winners, sorted(drawn)


class LotteryRoutineCmd(commands.CustomComponent):
    def __init__(self, bot: Gorenmu) -> None:
        self.bot = bot
        self.translations: Translations = Translations(bot=bot, parent=self)
        self.bot.RoutineHandler.add_routine_sync("lottery", self.routine)

    @routine.every().saturday.at("12:00")
    async def routine(self) -> None:
        """Weekly draw: computes the results and pays the winners."""
        try:
            await draw_flow(self.bot, self.translations.Routine)
        except Exception as error:
            self.bot.log.error(f"Lottery routine failed: {error}", exc_info=error)


async def setup(bot: Gorenmu) -> None:
    await bot.add_component(LotteryRoutineCmd(bot))
