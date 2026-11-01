import pytest
import pytest_asyncio

from bot.cogs.marry.commands.marry import MarryCmd
from bot.ext import Response
from bot.models import Cookies, User, Wedding
from tests.helpers.mock_classes import MockContext
from tests.tests.cogs.marry.marry.test_params import Params


@pytest_asyncio.fixture
async def interact(mock_bot):
    return MarryCmd(bot=mock_bot)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, helper, usage", Params.decorators)
async def test_decorators(interact, mock_context: MockContext, lang: str, helper: str, usage: str):
    await mock_context.prepare_context(lang, interact=interact)
    mock_context.Asserter.assert_string(interact.translations.Marry.deco_usage("+"), usage, strict=True)
    mock_context.Asserter.assert_string(interact.translations.Marry.deco_helper("+"), helper, strict=True)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, helper, usage", Params.decorators_age)
async def test_decorators_marryage(interact, mock_context: MockContext, lang: str, helper: str, usage: str):
    await mock_context.prepare_context(lang, interact=interact)
    mock_context.Asserter.assert_string(interact.translations.MarryAge.deco_usage("+"), usage, strict=True)
    mock_context.Asserter.assert_string(interact.translations.MarryAge.deco_helper("+"), helper, strict=True)


async def invoke_marry(interact, mock_context: MockContext, content: str) -> Response:
    return await interact.marry._callback(interact, mock_context, name=content)  # NOQA


async def invoke_marryage(interact, mock_context: MockContext, name: str, opcao: str = "") -> Response:
    return await interact.marryage._callback(interact, mock_context, name=name, opcao=opcao)  # NOQA


async def assert_response(mock_context: MockContext, response: Response, expected: str, success: bool):
    mock_context.Asserter.assert_string(response.response, expected=expected)
    mock_context.Asserter.assert_boolean(response.success, success)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.no_content)
async def test_no_content(interact, mock_context: MockContext, lang: str, expected: str):
    await mock_context.prepare_context(lang, interact=interact)
    await Cookies.create(user=mock_context.user)
    await assert_response(mock_context, await invoke_marry(interact, mock_context, content=""), expected, False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.yourself)
async def test_yourself(interact, mock_context: MockContext, lang, expected: str):  # NOQA
    await mock_context.prepare_context(lang, interact=interact)
    await assert_response(mock_context, await invoke_marry(interact, mock_context, content="username"), expected, False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.bot_marry)
async def test_marry_bot(interact, mock_context: MockContext, lang, expected: str):  # NOQA
    await mock_context.prepare_context(lang, interact=interact)
    await assert_response(mock_context, await invoke_marry(interact, mock_context, content="bot_name"), expected, False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.user_not_found)
async def test_marry_user_not_found(interact, mock_context: MockContext, lang, expected: str):  # NOQA
    await mock_context.prepare_context(lang, interact=interact)
    response = await invoke_marry(interact, mock_context, content="ghost_user")
    await assert_response(mock_context, response, expected, False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.bot_marryage)
async def test_marryage_bot(interact, mock_context: MockContext, lang, expected: str):  # NOQA
    await mock_context.prepare_context(lang, interact=interact)
    await assert_response(mock_context, await invoke_marryage(interact, mock_context, name="bot_name"), expected, False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.user_not_found)
async def test_marryage_user_not_found(interact, mock_context: MockContext, lang, expected: str):  # NOQA
    await mock_context.prepare_context(lang, interact=interact)
    response = await invoke_marryage(interact, mock_context, name="ghost_user")
    await assert_response(mock_context, response, expected, False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.not_married)
async def test_marryage_not_married(interact, mock_context: MockContext, lang, expected: str):  # NOQA
    await mock_context.prepare_context(lang, interact=interact)
    await assert_response(mock_context, await invoke_marryage(interact, mock_context, name="username"), expected, False)


async def create_wedding(user_1: User, user_2: User) -> Wedding:
    return await Wedding.create(user_1=user_1, user_2=user_2, active_marriage=True)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.married)
async def test_marryage_married_list(interact, mock_context: MockContext, lang, expected: str):  # NOQA
    await mock_context.prepare_context(lang, interact=interact)
    partner = await User.get_or_none(name="some_user_1")
    await create_wedding(mock_context.user, partner)
    await assert_response(mock_context, await invoke_marryage(interact, mock_context, name="username"), expected, True)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.no_divorces)
async def test_marryage_no_divorces(interact, mock_context: MockContext, lang, expected: str):  # NOQA
    await mock_context.prepare_context(lang, interact=interact)
    partner = await User.get_or_none(name="some_user_1")
    await create_wedding(mock_context.user, partner)
    await assert_response(
        mock_context, await invoke_marryage(interact, mock_context, name="username", opcao="divorcios"), expected, False
    )


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected, requested_by", Params.divorces)
async def test_marryage_divorced_list(interact, mock_context: MockContext, lang, expected, requested_by):  # NOQA
    await mock_context.prepare_context(lang, interact=interact)
    partner = await User.get_or_none(name="some_user_1")
    wedding = await create_wedding(mock_context.user, partner)
    await wedding.divorce(user_id=mock_context.user.id)
    response = await invoke_marryage(interact, mock_context, name="username", opcao="divórcios")
    mock_context.Asserter.assert_boolean(response.success, True)
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_string(response.response, requested_by)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.invalid_option)
async def test_marryage_invalid_option(interact, mock_context: MockContext, lang, expected: str):  # NOQA
    await mock_context.prepare_context(lang, interact=interact)
    await assert_response(
        mock_context, await invoke_marryage(interact, mock_context, name="username", opcao="banana"), expected, False
    )


# Divorce full use-case tests (both languages, with params)
async def invoke_divorce(interact, mock_context: MockContext, content: str) -> Response:
    return await interact.divorce._callback(interact, mock_context, name=content)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, helper, usage", Params.divorce_decorators)
async def test_divorce_decorators(interact, mock_context: MockContext, lang: str, helper: str, usage: str):
    await mock_context.prepare_context(lang, interact=interact)
    mock_context.Asserter.assert_string(interact.translations.Divorce.deco_usage("+"), usage, strict=True)
    mock_context.Asserter.assert_string(interact.translations.Divorce.deco_helper("+"), helper, strict=True)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.divorce_bot)
async def test_divorce_bot(interact, mock_context: MockContext, lang, expected: str):
    await mock_context.prepare_context(lang, interact=interact)
    await assert_response(
        mock_context, await invoke_divorce(interact, mock_context, content="bot_name"), expected, False
    )


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.divorce_yourself)
async def test_divorce_yourself(interact, mock_context: MockContext, lang, expected: str):
    await mock_context.prepare_context(lang, interact=interact)
    await assert_response(
        mock_context, await invoke_divorce(interact, mock_context, content="username"), expected, False
    )


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.divorce_not_married)
async def test_divorce_not_married(interact, mock_context: MockContext, lang, expected: str):
    await mock_context.prepare_context(lang, interact=interact)
    await assert_response(mock_context, await invoke_divorce(interact, mock_context, content="other"), expected, False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.divorce_user_not_found)
async def test_divorce_user_not_found(interact, mock_context: MockContext, lang, expected: str):
    await mock_context.prepare_context(lang, interact=interact)
    partner = await User.get_or_none(name="some_user_1")
    await create_wedding(mock_context.user, partner)
    await assert_response(
        mock_context, await invoke_divorce(interact, mock_context, content="ghost_user"), expected, False
    )


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.divorce_wrong_person)
async def test_divorce_wrong_person(interact, mock_context: MockContext, lang, expected: str):
    await mock_context.prepare_context(lang, interact=interact)
    partner = await User.get_or_none(name="some_user_1")
    await create_wedding(mock_context.user, partner)
    await User.create_or_none(user_id=98765, name="other")  # target must exist, but no wedding with this user
    await assert_response(mock_context, await invoke_divorce(interact, mock_context, content="other"), expected, False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.divorce_success)
async def test_divorce_success(interact, mock_context: MockContext, lang, expected: str):
    await mock_context.prepare_context(lang, interact=interact)
    partner = await User.create_or_none(user_id=98766, name="partner")
    await create_wedding(mock_context.user, partner)
    await assert_response(mock_context, await invoke_divorce(interact, mock_context, content="partner"), expected, True)
