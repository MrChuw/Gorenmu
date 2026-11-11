import datetime

import pytest

from bot.cogs.cookies.command.cookies import CookieCmd
from bot.ext import Response
from bot.models import Cookies
from bot.utils import Check
from tests.helpers.mock_classes import MockContext
from tests.tests.cogs.cookies.eat.test_params import Params


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, helper, usage", Params.decorators)
async def test_decorators(interact, mock_context: MockContext, lang: str, helper: str, usage: str):
    await mock_context.prepare_context(lang, interact=interact)
    mock_context.Asserter.assert_string(interact.translations.Eat.deco_usage("+"), usage)
    mock_context.Asserter.assert_string(interact.translations.Eat.deco_helper("+"), helper)


async def base_eat(
    interact: CookieCmd,
    mock_context: MockContext,
    lang: str,
    content: list,
    expected: list[str],
    amount: int = 1,
    success: bool = False,
):
    response = Response(mock_context)
    await mock_context.prepare_context(lang, interact=interact)
    await Check.cookie_check(mock_context, interact.translations)
    for num in range(amount):
        response: Response = await interact.eat._callback(interact, mock_context, *content)  # NOQA
        mock_context.Asserter.assert_string(response.response, expected[num])
    mock_context.Asserter.assert_boolean(response.success, success)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.with_nothing)
async def test_with_nothing(interact, mock_context: MockContext, lang: str, expected: list[str]):
    await base_eat(interact, mock_context, lang=lang, content=[], expected=expected, success=True)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.amount_zero)
async def test_amount_zero(interact, mock_context: MockContext, lang: str, expected: list[str]):
    await base_eat(
        interact,
        mock_context,
        lang=lang,
        content=["0"],
        expected=expected,
        success=False,
    )


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.amount_negative)
async def test_amount_negative(interact, mock_context: MockContext, lang: str, expected: list[str]):
    await base_eat(
        interact,
        mock_context,
        lang=lang,
        content=["-1"],
        expected=expected,
        success=False,
    )


# @pytest.mark.asyncio
# @pytest.mark.parametrize("lang, expected", Params.multiple_amount)
# async def test_multiple_amount(interact, mock_context: MockContext, lang: str, expected: list[str]):
#     await base_eat(
#         interact,
#         mock_context,
#         lang=lang,
#         content=["2"],
#         expected=expected,
#         success=True,
#     )


# @pytest.mark.asyncio
# @pytest.mark.parametrize("lang, expected", Params.cooldown)
# async def test_cooldown(interact, mock_context: MockContext, lang: str, expected: list[str]):
#     await base_eat(
#         interact,
#         mock_context,
#         lang=lang,
#         content=["1"],
#         amount=3,
#         expected=expected,
#         success=False,
#     )


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.not_enough_cookies)
async def test_not_enough_cookies(interact, mock_context: MockContext, lang: str, expected: str):
    cooldown = datetime.datetime.now(datetime.UTC) - datetime.timedelta(hours=11)
    await mock_context.prepare_context(lang, interact=interact)
    await Check.cookie_check(mock_context, interact.translations)
    cookie = await Cookies.get_cookie(mock_context, interact.translations)
    assert isinstance(cookie, Cookies)
    cookie.cooldown = cooldown
    await cookie.save()
    response: Response = await interact.eat._callback(interact, mock_context, "5")
    cookie = await Cookies.get(user=mock_context.user)
    stored = cookie.cooldown if cookie.cooldown.tzinfo else cookie.cooldown.replace(tzinfo=datetime.UTC)
    mock_context.Asserter.assert_string(response.response, expected[0])
    mock_context.Asserter.assert_boolean(response.success, False)
    assert stored == cooldown
