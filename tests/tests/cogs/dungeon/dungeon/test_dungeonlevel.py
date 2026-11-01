import pytest
import pytest_asyncio

from bot.cogs.dungeon.commands.dungeonlevel import DungeonLevelCmd
from bot.ext import Response
from bot.models.user import User
from tests.helpers.mock_classes import MockContext
from tests.tests.cogs.dungeon.dungeon.helpers import create_player
from tests.tests.cogs.dungeon.dungeon.test_params import Params


@pytest_asyncio.fixture
async def interact(mock_bot):
    return DungeonLevelCmd(bot=mock_bot)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, helper, usage", Params.dungeonlevel_decorators)
async def test_decorators(interact, mock_context: MockContext, lang: str, helper: str, usage: str):
    await mock_context.prepare_context(lang, interact=interact)
    mock_context.Asserter.assert_string(interact.translations.DungeonLevel.deco_usage("+"), usage, strict=True)
    mock_context.Asserter.assert_string(interact.translations.DungeonLevel.deco_helper("+"), helper, strict=True)


async def base_dungeon(
    interact,
    mock_context: MockContext,
    lang: str,
    content: str,
    expected: str | None = None,
    re_expected: str | None = None,
    success: bool = False,
):
    await mock_context.prepare_context(lang, interact=interact)
    response: Response = await interact.dungeonlevel._callback(self=interact, ctx=mock_context, name=content)
    mock_context.Asserter.assert_string(response.response, expected=expected, re_expected=re_expected)
    mock_context.Asserter.assert_boolean(response.success, success)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.dungeonlevel_bot_nick)
async def test_bot_nick(interact, mock_context: MockContext, lang: str, expected: str):
    await base_dungeon(
        interact, mock_context, lang=lang, content=interact.bot.bot_user.name, expected=expected, success=False
    )


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.dungeonlevel_own_status)
async def test_own_player_status(interact, mock_context: MockContext, lang: str, expected: str):
    user = await User.get(id=mock_context.user.id)
    await create_player(
        user=user, class_="w", gender="M", sub_class="B", dungeon=1, wins=5, defeats=3, level=15, xp=120
    )
    await base_dungeon(interact, mock_context, lang=lang, content="", expected=expected, success=True)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.dungeonlevel_player_not_found)
async def test_player_not_found(interact, mock_context: MockContext, lang: str, expected: str):
    other_context = MockContext("other_user", 22222, "channelname", 123456, mock_context.bot)
    await other_context.prepare_context(lang)
    await base_dungeon(interact, mock_context, lang=lang, content="other_user", expected=expected, success=False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.dungeonlevel_user_not_found)
async def test_user_not_found(interact, mock_context: MockContext, lang: str, expected: str):
    await base_dungeon(interact, mock_context, lang=lang, content="missing_user", expected=expected, success=False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.dungeonlevel_no_class_chosen)
async def test_no_class_chosen(interact, mock_context: MockContext, lang: str, expected: str):
    user = await User.get(id=mock_context.user.id)
    await create_player(user=user, class_="w", gender="M", sub_class="", dungeon=1)
    await base_dungeon(interact, mock_context, lang=lang, content="", expected=expected, success=False)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.dungeonlevel_not_played)
async def test_not_played(interact, mock_context: MockContext, lang: str, expected: str):
    await base_dungeon(interact, mock_context, lang=lang, content="", expected=expected, success=False)


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "lang, class_, gender, sub_class, level, expected_sub_class, mention, wins_label, defeats_label",
    Params.dungeonlevel_class_names,
)
async def test_player_subclass_and_level(
    interact,
    mock_context: MockContext,
    lang: str,
    class_: str,
    gender: str,
    sub_class: str,
    level: int,
    expected_sub_class: str,
    mention: str,
    wins_label: str,
    defeats_label: str,
):
    user = await User.get(id=mock_context.user.id)
    await create_player(user=user, class_=class_, gender=gender, sub_class=sub_class, level=level, xp=42)
    await base_dungeon(
        interact,
        mock_context,
        lang=lang,
        content="",
        expected=(
            f"{mention}: {expected_sub_class} | Level {level} | XP 42 | Total 0 | "
            f"{wins_label} 0 | {defeats_label} 0 | Winrate 0.00%"
        ),
        success=True,
    )
