import datetime

import pytest
import pytest_asyncio

from bot.cogs.lottery.commands.routine import LotteryRoutineCmd, draw_results
from bot.ext.routines import Day
from bot.models import Cookies, Lottery, LotteryBank, Reminder, User
from tests.helpers.mock_classes import MockContext
from tests.tests.cogs.lottery.routine.test_params import Params

DRAWN = [1, 2, 3, 4, 5, 6]


@pytest_asyncio.fixture
async def interact(mock_bot):
    return LotteryRoutineCmd(bot=mock_bot)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.remind_message)
async def test_remind_message(interact: LotteryRoutineCmd, mock_context: MockContext, lang: str, expected: str):
    await mock_context.prepare_context(lang, interact=interact)
    mock_context.Asserter.assert_string(
        interact.translations.Routine.remind_message(50, "1, 2", lang), expected, strict=True
    )


@pytest.mark.asyncio
async def test_routine_schedule(interact: LotteryRoutineCmd, mock_context: MockContext):
    await mock_context.prepare_context("en", interact=interact)
    assert interact.routine._slots == [(Day.SATURDAY, datetime.time(hour=12))]


def fixed_draw(monkeypatch: pytest.MonkeyPatch) -> None:
    """Pins the drawn numbers so the payout math is deterministic."""
    monkeypatch.setattr("random.shuffle", lambda _sequence: None)
    monkeypatch.setattr("random.sample", lambda _population, _k: list(DRAWN))


async def make_winner_user(user_id: int, name: str, language: str, stocked: int = 10) -> User:
    user = await User.create(id=user_id, name=name, language=language)
    await Cookies.create(user=user, stocked=stocked)
    return user


async def seed_draw(quantity: int = 0, accumulated_quantity: int = 0) -> LotteryBank:
    return await LotteryBank.create(quantity=quantity, accumulated_quantity=accumulated_quantity)


@pytest.mark.asyncio
async def test_draw_winners(interact: LotteryRoutineCmd, mock_context: MockContext, monkeypatch: pytest.MonkeyPatch):
    await mock_context.prepare_context("en", interact=interact)
    fixed_draw(monkeypatch)

    bank = await seed_draw(quantity=60, accumulated_quantity=40)  # pool = 100
    user_en = await make_winner_user(424242, "winner_en", "en")
    user_pt = await make_winner_user(424243, "winner_pt", "pt_BR")
    six_hits = await Lottery.create(user=user_en, bet_value=5, numbers=list(DRAWN), draw=bank)
    three_hits = await Lottery.create(user=user_pt, bet_value=5, numbers=[1, 2, 3, 7, 8, 9], draw=bank)

    # HIT_PERCENTAGES: 3: 10%, 4: 20%, 5: 30%, 6: 40%
    # Pool = 100.
    # 6 hits tier (40% of 100 = 40 cookies) -> winner_en gets 40.
    # 3 hits tier (10% of 100 = 10 cookies) -> winner_pt gets 10.
    # Tiers 4 and 5 have no winners (20 + 30 = 50 cookies unclaimed -> roll over).
    winners, drawn = await draw_results(mock_context.bot, interact.translations.Routine, bank, 100)

    assert drawn == DRAWN
    assert set(winners) == {"winner_en", "winner_pt"}
    mock_context.Asserter.assert_number(winners["winner_en"].gain, 40, strict=True)
    mock_context.Asserter.assert_number(winners["winner_pt"].gain, 10, strict=True)

    for ticket, earned in ((six_hits, 40), (three_hits, 10)):
        await ticket.refresh_from_db()
        assert ticket.closed is True
        assert ticket.closed_in is not None
        mock_context.Asserter.assert_number(ticket.earned, earned, strict=True)
        assert ticket.draw_sorted_numbers == [DRAWN if ticket is six_hits else [1, 2, 3]]

    cookies_en = await Cookies.get(user_id=user_en.id)
    cookies_pt = await Cookies.get(user_id=user_pt.id)
    mock_context.Asserter.assert_number(cookies_en.stocked, 10 + 40, strict=True)
    mock_context.Asserter.assert_number(cookies_pt.stocked, 10 + 10, strict=True)

    reminders = await Reminder.all()
    by_user = {reminder.to_user_id: reminder for reminder in reminders}  # ty: ignore[unresolved-attribute]
    assert set(by_user) == {user_en.id, user_pt.id}
    mock_context.Asserter.assert_string(
        by_user[user_en.id].content, "You won 40 cookies in the lottery! The winning tickets were: 1", strict=True
    )
    mock_context.Asserter.assert_string(
        by_user[user_pt.id].content, "Você ganhou 10 cookies na lotérica! Os tickets ganhadores foram: 2", strict=True
    )
    assert all(reminder.from_user_id == int(mock_context.bot.bot_id) for reminder in reminders)  # ty: ignore[unresolved-attribute]

    await bank.refresh_from_db()
    assert bank.closed is True
    assert bank.closed_in is not None
    assert bank.drawn_numbers == DRAWN

    next_bank = await LotteryBank.get_or_none(closed=False, accumulated=True)
    assert next_bank is not None
    assert next_bank.id != bank.id
    mock_context.Asserter.assert_number(next_bank.quantity, 0, strict=True)
    # Unclaimed from tiers 4 (20) and 5 (30) = 50 cookies rollover
    mock_context.Asserter.assert_number(next_bank.accumulated_quantity, 50, strict=True)


@pytest.mark.asyncio
async def test_draw_no_winners(interact: LotteryRoutineCmd, mock_context: MockContext, monkeypatch: pytest.MonkeyPatch):
    await mock_context.prepare_context("en", interact=interact)
    fixed_draw(monkeypatch)

    bank = await seed_draw(quantity=40, accumulated_quantity=60)  # pool = 100 rolls over
    user = await make_winner_user(424244, "loser", "en")
    ticket = await Lottery.create(user=user, bet_value=5, numbers=[10, 20, 30], draw=bank)

    winners, drawn = await draw_results(mock_context.bot, interact.translations.Routine, bank, 100)

    assert drawn == DRAWN
    assert winners == {}
    await ticket.refresh_from_db()
    assert ticket.closed is True
    assert ticket.closed_in is not None
    mock_context.Asserter.assert_number(ticket.earned, 0, strict=True)
    assert ticket.draw_sorted_numbers == [[]]
    assert not await Reminder.all().exists()

    cookies = await Cookies.get(user_id=user.id)
    mock_context.Asserter.assert_number(cookies.stocked, 10, strict=True)

    await bank.refresh_from_db()
    assert bank.closed is True
    assert bank.drawn_numbers == DRAWN

    next_bank = await LotteryBank.get_or_none(closed=False, accumulated=True)
    assert next_bank is not None
    assert next_bank.id != bank.id
    mock_context.Asserter.assert_number(next_bank.accumulated_quantity, 100, strict=True)


@pytest.mark.asyncio
async def test_draw_multi_card_ticket(
    interact: LotteryRoutineCmd, mock_context: MockContext, monkeypatch: pytest.MonkeyPatch
):
    await mock_context.prepare_context("en", interact=interact)
    fixed_draw(monkeypatch)

    bank = await seed_draw(quantity=100, accumulated_quantity=0)  # pool = 100
    user = await make_winner_user(424245, "multi_card", "en")
    ticket = await Lottery.create(user=user, bet_value=11, numbers=[1, 2, 3, 4, 5, 6, 7], draw=bank)

    winners, drawn = await draw_results(mock_context.bot, interact.translations.Routine, bank, 100)

    assert drawn == DRAWN
    assert set(winners) == {"multi_card"}
    # The 7 numbers split into 7 cards: one card with 6 hits and 6 cards with 5 hits.
    # 6 hits tier (40% of 100 = 40) -> 1 card gets 40.
    # 5 hits tier (30% of 100 = 30) -> split among 6 cards (30 // 6 = 5 each).
    # Total gain = 40 + (6 * 5) = 70 cookies.
    mock_context.Asserter.assert_number(winners["multi_card"].gain, 70, strict=True)

    await ticket.refresh_from_db()
    assert ticket.closed is True
    mock_context.Asserter.assert_number(ticket.earned, 70, strict=True)
    assert len(ticket.draw_sorted_numbers) == 7
    assert ticket.draw_sorted_numbers[0] == DRAWN
    assert all(len(entry) == 5 for entry in ticket.draw_sorted_numbers[1:])

    cookies = await Cookies.get(user_id=user.id)
    mock_context.Asserter.assert_number(cookies.stocked, 10 + 70, strict=True)
