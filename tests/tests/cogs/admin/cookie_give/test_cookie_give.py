import pytest

from tests.helpers.mock_classes import MockContext
from tests.tests.cogs.admin.cookie_give.test_params import Params


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, helper, usage", Params.decorators)
async def test_decorators(interact, mock_context: MockContext, lang: str, helper: str, usage: str):
    await mock_context.prepare_context(lang, interact=interact)
    mock_context.Asserter.assert_string(interact.translations.CookieGive.deco_usage("+"), usage)
    mock_context.Asserter.assert_string(interact.translations.CookieGive.deco_helper("+"), helper)
