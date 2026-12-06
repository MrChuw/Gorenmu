import datetime
import logging

import pytest
import pytest_asyncio

from bot.cogs.lottery.commands.lottery import LotteryCmd
from bot.cogs.lottery.data import tools
from bot.ext import Response
from bot.models import Cookies, Lottery, LotteryBank
from bot.utils import Check
from tests.helpers.mock_classes import MockContext
from tests.tests.cogs.lottery.bet.test_params import Params as BetParams
from tests.tests.cogs.lottery.lottery.test_params import Params


@pytest_asyncio.fixture
async def interact_lottery(mock_bot):
    return LotteryCmd(bot=mock_bot)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, helper, usage", Params.decorators)
async def test_decorators(interact_lottery, mock_context: MockContext, lang: str, helper: str, usage: str):
    await mock_context.prepare_context(lang, interact=interact_lottery)
    mock_context.Asserter.assert_string(interact_lottery.translations.Lottery.deco_usage("+"), usage)
    mock_context.Asserter.assert_string(interact_lottery.translations.Lottery.deco_helper("+"), helper)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, helper, usage", Params.check_decorators)
async def test_check_decorators(interact_lottery, mock_context: MockContext, lang: str, helper: str, usage: str):
    await mock_context.prepare_context(lang, interact=interact_lottery)
    mock_context.Asserter.assert_string(interact_lottery.translations.Check.deco_usage("+"), usage)
    mock_context.Asserter.assert_string(interact_lottery.translations.Check.deco_helper("+"), helper)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, helper, usage", Params.ticket_decorators)
async def test_ticket_decorators(interact_lottery, mock_context: MockContext, lang: str, helper: str, usage: str):
    await mock_context.prepare_context(lang, interact=interact_lottery)
    mock_context.Asserter.assert_string(interact_lottery.translations.Ticket.deco_usage("+"), usage)
    mock_context.Asserter.assert_string(interact_lottery.translations.Ticket.deco_helper("+"), helper)


async def prepare(mock_context: MockContext, lang: str, interact=None) -> None:
    await mock_context.prepare_context(lang, interact=interact)
    await Check.lottery_seed(mock_context)
    await mock_context.create_cookie(mock_context.user, stocked=8534)


async def create_ticket(
    mock_context: MockContext,
    closed: bool = False,
    earned: int = 0,
    drawn: list[int] | None = None,
    bet_value: int = tools.MINIMUM_COST,
    numbers: list[int] | None = None,
) -> Lottery:
    bank = await LotteryBank.get_or_none(closed=False, accumulated=True) or await LotteryBank.create()
    if drawn:
        bank.drawn_numbers = drawn
        await bank.save()
    return await Lottery.create(
        user=mock_context.user,
        bet_value=bet_value,
        numbers=numbers or [1, 2, 3],
        closed=closed,
        earned=earned,
        closed_in=datetime.datetime.now(datetime.UTC) if closed else None,
        draw=bank,
    )


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.invalid_option)
async def test_invalid_option(interact_lottery, mock_context: MockContext, lang: str, expected: str):
    await mock_context.prepare_context(lang, interact=interact_lottery)
    response: Response = await interact_lottery.lottery._callback(interact_lottery, mock_context)
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", BetParams.lottery_lock)
async def test_lottery_lock(interact_lottery, mock_context: MockContext, lang: str, expected: str):
    await mock_context.prepare_context(lang, interact=interact_lottery)
    async with tools.bet_lock:
        response: Response = await interact_lottery.bet._callback(interact_lottery, mock_context, content="1 2 3")
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", BetParams.bet_place)
async def test_bet_subcommand(interact_lottery, mock_context: MockContext, lang: str, expected: str):
    await prepare(mock_context, lang, interact=interact_lottery)
    response: Response = await interact_lottery.bet._callback(interact_lottery, mock_context, content="1 2 3 4 5 6")
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, True)
    cookie = await Cookies.get(user=mock_context.user)
    mock_context.Asserter.assert_number(cookie.stocked, 8534 - tools.MINIMUM_COST, strict=True)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.no_active_bets_found)
async def test_check_default_empty(interact_lottery, mock_context: MockContext, lang: str, expected: str):
    await prepare(mock_context, lang, interact=interact_lottery)
    response: Response = await interact_lottery.check._callback(interact_lottery, mock_context)
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.active_bets)
async def test_check_default_current(interact_lottery, mock_context: MockContext, lang: str, expected: str):
    await prepare(mock_context, lang, interact=interact_lottery)
    await create_ticket(mock_context)
    await create_ticket(mock_context)
    response: Response = await interact_lottery.check._callback(interact_lottery, mock_context)
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, True)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, scope, expected", Params.check_old_empty)
async def test_check_old_empty(interact_lottery, mock_context: MockContext, lang: str, scope: str, expected: str):
    await prepare(mock_context, lang, interact=interact_lottery)
    response: Response = await interact_lottery.check._callback(interact_lottery, mock_context, scope)
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, scope, expected", Params.old_bets)
async def test_check_old(interact_lottery, mock_context: MockContext, lang: str, scope: str, expected: str):
    await prepare(mock_context, lang, interact=interact_lottery)
    await create_ticket(mock_context, closed=True)
    await create_ticket(mock_context, closed=True)
    response: Response = await interact_lottery.check._callback(interact_lottery, mock_context, scope)
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, True)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, scope, expected", Params.check_current)
async def test_check_current(interact_lottery, mock_context: MockContext, lang: str, scope: str, expected: str):
    await prepare(mock_context, lang, interact=interact_lottery)
    await create_ticket(mock_context)
    await create_ticket(mock_context)
    response: Response = await interact_lottery.check._callback(interact_lottery, mock_context, scope)
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, True)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.invalid_scope)
async def test_check_invalid(interact_lottery, mock_context: MockContext, lang: str, expected: str):
    await prepare(mock_context, lang, interact=interact_lottery)
    response: Response = await interact_lottery.check._callback(interact_lottery, mock_context, "banana")
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.no_bet_id)
async def test_no_bet_id(interact_lottery, mock_context: MockContext, lang: str, expected: str):
    await prepare(mock_context, lang, interact=interact_lottery)
    response: Response = await interact_lottery.ticket._callback(interact_lottery, mock_context, "999")
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.ticket_id_invalid)
async def test_ticket_id_invalid(interact_lottery, mock_context: MockContext, lang: str, expected: str):
    await prepare(mock_context, lang, interact=interact_lottery)
    for ticket_id in ("abc", "1 2"):
        response: Response = await interact_lottery.ticket._callback(interact_lottery, mock_context, ticket_id)
        mock_context.Asserter.assert_string(response.response, expected)
        mock_context.Asserter.assert_boolean(response.success, False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.ticket_open)
async def test_ticket_open(interact_lottery, mock_context: MockContext, lang: str, expected: str):
    await prepare(mock_context, lang, interact=interact_lottery)
    ticket = await create_ticket(mock_context, numbers=[1, 2, 3])
    response: Response = await interact_lottery.ticket._callback(interact_lottery, mock_context, str(ticket.id))
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, True)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.ticket_closed)
async def test_ticket_closed(interact_lottery, mock_context: MockContext, lang: str, expected: str):
    await prepare(mock_context, lang, interact=interact_lottery)
    ticket = await create_ticket(mock_context, closed=True, numbers=[1, 2, 3], drawn=[7, 8, 9])
    response: Response = await interact_lottery.ticket._callback(interact_lottery, mock_context, str(ticket.id))
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, True)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.ticket_won)
async def test_ticket_won(interact_lottery, mock_context: MockContext, lang: str, expected: str):
    await prepare(mock_context, lang, interact=interact_lottery)
    ticket = await create_ticket(mock_context, closed=True, earned=50, numbers=[1, 2, 3], drawn=[7, 8, 9])
    response: Response = await interact_lottery.ticket._callback(interact_lottery, mock_context, str(ticket.id))
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, True)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.unexpected_error)
async def test_unexpected_error_bet(interact_lottery, mock_context: MockContext, lang: str, expected: str, caplog):
    await mock_context.prepare_context(lang, interact=interact_lottery)
    with caplog.at_level(logging.ERROR):
        async with (
            mock_context.MockBuilder.Commands.bet_flow(side_effect=Exception("fail"))
            .Bot.silence_errors()
            .Errors.send_bug()
        ):
            response: Response = await interact_lottery.bet._callback(interact_lottery, mock_context, content="1 2 3")
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, False)
    mock_context.MockBuilder.patched.send_bug.assert_awaited_once()


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.unexpected_error)
async def test_unexpected_error_check(interact_lottery, mock_context: MockContext, lang: str, expected: str, caplog):
    await prepare(mock_context, lang, interact=interact_lottery)
    with caplog.at_level(logging.ERROR):
        async with (
            mock_context.MockBuilder.Commands.consultation_history(side_effect=Exception("fail"))
            .Bot.silence_errors()
            .Errors.send_bug()
        ):
            response: Response = await interact_lottery.check._callback(interact_lottery, mock_context)
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, False)
    mock_context.MockBuilder.patched.send_bug.assert_awaited_once()


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.unexpected_error)
async def test_unexpected_error_ticket(interact_lottery, mock_context: MockContext, lang: str, expected: str, caplog):
    await prepare(mock_context, lang, interact=interact_lottery)
    with caplog.at_level(logging.ERROR):
        async with (
            mock_context.MockBuilder.Commands.ticket(side_effect=Exception("fail"))
            .Bot.silence_errors()
            .Errors.send_bug()
        ):
            response: Response = await interact_lottery.ticket._callback(interact_lottery, mock_context, "1")
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, False)
    mock_context.MockBuilder.patched.send_bug.assert_awaited_once()
