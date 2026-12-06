import logging

import pytest
import pytest_asyncio

from bot.cogs.lottery.commands.bet import BetCmd
from bot.cogs.lottery.data import tools
from bot.ext import Response
from bot.models import Cookies, Lottery, LotteryBank
from bot.utils import Check
from tests.helpers.mock_classes import MockContext
from tests.tests.cogs.lottery.bet.test_params import Params


@pytest_asyncio.fixture
async def interact(mock_bot):
    return BetCmd(bot=mock_bot)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, helper, usage", Params.decorators)
async def test_decorators(interact, mock_context: MockContext, lang: str, helper: str, usage: str):
    await mock_context.prepare_context(lang, interact=interact)
    mock_context.Asserter.assert_string(interact.translations.Bet.deco_usage("+"), usage)
    mock_context.Asserter.assert_string(interact.translations.Bet.deco_helper("+"), helper)


async def base_bet(
    interact: BetCmd,
    mock_context: MockContext,
    lang: str,
    content: str,
    stocked: int = 8534,
) -> Response:
    await mock_context.prepare_context(lang, interact=interact)
    await Check.lottery_seed(mock_context)
    await mock_context.create_cookie(mock_context.user, stocked=stocked)
    return await interact.bet._callback(interact, mock_context, content=content)  # NOQA


async def call_and_assert(
    interact: BetCmd,
    mock_context: MockContext,
    lang: str,
    content: str,
    expected: str,
    success: bool,
    stocked: int = 8534,
) -> Response:
    response = await base_bet(interact, mock_context, lang=lang, content=content, stocked=stocked)
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, success)
    return response


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.lottery_lock)
async def test_lottery_lock(interact, mock_context: MockContext, lang: str, expected: str):
    await mock_context.prepare_context(lang, interact=interact)
    async with tools.bet_lock:
        response: Response = await interact.bet._callback(interact, mock_context, content="1 2 3")
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.not_enough_cookies)
async def test_not_enough_cookies(interact, mock_context: MockContext, lang: str, expected: str):
    await call_and_assert(
        interact, mock_context, lang=lang, content="1 2 3", expected=expected, success=False, stocked=0
    )


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.only_numbers)
async def test_only_numbers(interact, mock_context: MockContext, lang: str, expected: str):
    await call_and_assert(interact, mock_context, lang=lang, content="0 1 2", expected=expected, success=False)
    await call_and_assert(interact, mock_context, lang=lang, content="1 a 3", expected=expected, success=False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.duplicate_numbers)
async def test_duplicate_numbers(interact, mock_context: MockContext, lang: str, expected: str):
    await call_and_assert(interact, mock_context, lang=lang, content="1 1 2", expected=expected, success=False)
    await call_and_assert(interact, mock_context, lang=lang, content="7, 07, 3", expected=expected, success=False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.minimum_bet)
async def test_minimum_bet(interact, mock_context: MockContext, lang: str, expected: str):
    await call_and_assert(interact, mock_context, lang=lang, content="1 2", expected=expected, success=False)
    await call_and_assert(interact, mock_context, lang=lang, content="", expected=expected, success=False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.too_much_numbers)
async def test_too_much_numbers(interact, mock_context: MockContext, lang: str, expected: str):
    content = " ".join(str(number) for number in range(1, 17))
    await call_and_assert(interact, mock_context, lang=lang, content=content, expected=expected, success=False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.bet_place)
async def test_bet_place(interact, mock_context: MockContext, lang: str, expected: str):
    await call_and_assert(interact, mock_context, lang=lang, content="1 2 3 4 5 6", expected=expected, success=True)

    cookie = await Cookies.get(user=mock_context.user)
    mock_context.Asserter.assert_number(cookie.stocked, 8534 - tools.MINIMUM_COST, strict=True)
    ticket = await Lottery.get_or_none(user_id=mock_context.user.id)
    assert ticket is not None
    assert ticket.numbers == [1, 2, 3, 4, 5, 6]
    assert ticket.bet_value == tools.MINIMUM_COST
    assert ticket.closed is False
    bank = await LotteryBank.get_or_none(closed=False, accumulated=True)
    assert bank is not None
    assert bank.quantity == tools.MINIMUM_COST
    await ticket.fetch_related("draw")
    assert ticket.draw.id == bank.id


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.bet_place_tiered)
async def test_bet_place_tiered(interact, mock_context: MockContext, lang: str, expected: str):
    await call_and_assert(interact, mock_context, lang=lang, content="1 2 3 4 5 6 7", expected=expected, success=True)

    cookie = await Cookies.get(user=mock_context.user)
    mock_context.Asserter.assert_number(cookie.stocked, 8534 - tools.bet_cost(7), strict=True)
    bank = await LotteryBank.get_or_none(closed=False, accumulated=True)
    assert bank is not None
    assert bank.quantity == tools.bet_cost(7)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.unexpected_error)
async def test_unexpected_error(interact, mock_context: MockContext, lang: str, expected: str, caplog):
    await mock_context.prepare_context(lang, interact=interact)
    with caplog.at_level(logging.ERROR):
        async with (
            mock_context.MockBuilder.Commands.bet_flow(side_effect=Exception("fail"))
            .Bot.silence_errors()
            .Errors.send_bug()
        ):
            response: Response = await interact.bet._callback(interact, mock_context, content="1 2 3")
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, False)
    mock_context.MockBuilder.patched.send_bug.assert_awaited_once()
