"""Shared lottery helpers, ported from the old LotericaTools/apostas cog.

All flows are plain command flows now (no conversation state): the group
subcommands and the standalone bet command call these helpers directly.
"""

from __future__ import annotations

import asyncio
import datetime
from typing import TYPE_CHECKING

from bot.ext import Response
from bot.models import Lottery, LotteryBank
from bot.models.user_extras.cookies import Cookies

from .classes import betting_tiers

if TYPE_CHECKING:
    from bot.ext import Context

# Values mirror the old LotericaTools defaults.
MINIMUM_COST = 5  # bets with up to 6 numbers cost this.
MAXIMUM_SIMPLE = 6  # amounts above this fall back to the tier table.
MAXIMUM_NUMBERS = 15  # bets with more numbers are refused.

betting_values: dict[int, int] = {amount: tier.value for amount, tier in betting_tiers.items()}

# Holds the "is the draw being processed?" state: bets are refused while the
# results are being computed (old ctx.bot.aposta_lock).
bet_lock: asyncio.Lock = asyncio.Lock()


def user_lang(ctx: Context) -> str:
    return getattr(getattr(ctx, "user", None), "language", None) or "en"


def numbers_from_text(content: str) -> list[str]:
    """Split raw command text into number tokens (spaces and commas accepted)."""
    return [token for token in content.replace(",", " ").split() if token.strip()]


def _normalize_number(token: str) -> str | None:
    """Checks digits 1..60 and normalizes to the plain decimal form."""
    if not token.isdigit() or not 1 <= int(token) <= 60:
        return None
    return str(int(token))


def validate_numbers(translations, tokens: list[str], ctx: Context) -> Response | list[str]:
    """Only digits from 1 to 60, no duplicates and at least 3 picks.

    Mirrors the old LotericaTools.check_numeros_async.
    """
    numbers: list[str] = []
    for token in tokens:
        number = _normalize_number(token)
        if number is None:
            return translations.only_numbers(ctx=ctx)
        if number in numbers:
            return translations.duplicate_numbers(ctx=ctx)
        numbers.append(number)
    if len(numbers) < 3:
        return translations.minimum_bet(ctx=ctx)
    return numbers


def bet_cost(amount: int) -> int:
    """Cost of a bet with ``amount`` picked numbers (caller keeps it <= 15)."""
    if amount <= MAXIMUM_SIMPLE:
        return MINIMUM_COST
    return betting_values[amount]


async def bet_flow(ctx: Context, translations, bet_translations, content: str) -> Response:
    """Shared flow for ``+bet`` and ``+lottery bet``: validate and place the bet."""
    if bet_lock.locked():
        return bet_translations.lottery_lock(ctx=ctx)
    cookie = await Cookies.get_cookie(ctx, translations)
    if isinstance(cookie, Response):
        return cookie
    if cookie.stocked < MINIMUM_COST:
        return bet_translations.not_enough_cookies(value=MINIMUM_COST, ctx=ctx)
    tokens = numbers_from_text(content)
    numbers = validate_numbers(bet_translations, tokens, ctx)
    if isinstance(numbers, Response):
        return numbers
    return await place_bet(ctx, bet_translations, cookie, numbers)


async def place_bet(ctx: Context, translations, cookie: Cookies, numbers: list[str]) -> Response:
    """Refuses oversized bets, charges the cookies and creates the ticket.

    Mirrors the old aposta command flow (tier cost, bank feed, deduction).
    """
    amount = len(numbers)
    if amount > MAXIMUM_NUMBERS:
        return translations.too_much_numbers(ctx=ctx)
    cost = bet_cost(amount)
    if cookie.stocked < cost:
        return translations.not_enough_cookies(value=cost, ctx=ctx)
    bank = await LotteryBank.get_or_none(closed=False, accumulated=True)
    if bank is None:
        bank = await LotteryBank.create()
    async with bet_lock:
        ticket = await Lottery.create(
            user=ctx.user,
            bet_value=cost,
            numbers=[int(number) for number in numbers],
            closed=False,
            earned=0,
            draw=bank,
        )
        await cookie.reduce_update(cost)
        await bank.add(cost)
    return translations.bet_place(numbers=" ".join(numbers), value=cost, ticket=ticket.id, ctx=ctx)


async def consultation_history(ctx: Context, translations, past: bool) -> Response:
    """Lists the user's closed (past) or open (current) bets with total value."""
    bets = await Lottery.filter(user_id=ctx.user.id, closed=past)
    ids = ", ".join(str(bet.id) for bet in bets)
    value = sum(bet.bet_value for bet in bets)
    if past:
        if not bets:
            return translations.no_old_bets_found(ctx=ctx)
        return translations.old_bets(ids=ids, value=value, ctx=ctx)
    if not bets:
        return translations.no_active_bets_found(ctx=ctx)
    return translations.active_bets(ids=ids, value=value, ctx=ctx)


async def ticket(ctx: Context, translations, ticket_id: int) -> Response:
    """Looks up one of the user's tickets and describes it (old ticket flow)."""
    ticket = await Lottery.get_or_none(id=ticket_id, user_id=ctx.user.id)
    if ticket is None:
        return translations.no_bet_id(ctx=ctx)
    await ticket.fetch_related("draw")
    humanize = translations.parent.SupportTools.TimeTools.Humanize(user_lang(ctx))
    numbers = ", ".join(str(number) for number in (ticket.numbers or []))
    created = humanize.precisedelta(ticket.created_ago, minimum_unit="seconds", format="%0.0f")
    if ticket.closed and ticket.closed_in:
        closed = humanize.precisedelta(
            datetime.datetime.now(datetime.UTC) - ticket.closed_in, minimum_unit="seconds", format="%0.0f"
        )
        drawn = ", ".join(str(number) for number in (ticket.draw.drawn_numbers or []))
        if not ticket.earned:
            return translations.ticket_closed(
                value=ticket.bet_value,
                closed=closed,
                numbers=numbers,
                drawn=drawn,
                id=ticket.draw.id,
                ctx=ctx,
            )
        return translations.ticket_won(
            value=ticket.bet_value,
            closed=closed,
            numbers=numbers,
            drawn=drawn,
            id=ticket.draw.id,
            earned=ticket.earned,
            ctx=ctx,
        )
    return translations.ticket_open(
        value=ticket.bet_value,
        created=created,
        numbers=numbers,
        id=ticket.draw.id,
        ctx=ctx,
    )
