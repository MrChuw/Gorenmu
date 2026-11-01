import pytest
import pytest_asyncio

from bot.cogs.dungeon.commands.dungeonrank import DungeonRankCmd
from bot.ext import Response
from tests.helpers.mock_classes import MockContext
from tests.tests.cogs.dungeon.dungeon.helpers import create_player
from tests.tests.cogs.dungeon.dungeon.test_params import Params


@pytest_asyncio.fixture
async def interact(mock_bot):
    return DungeonRankCmd(bot=mock_bot)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, helper, usage", Params.dungeonrank_decorators)
async def test_decorators(interact, mock_context: MockContext, lang: str, helper: str, usage: str):
    await mock_context.prepare_context(lang, interact=interact)
    mock_context.Asserter.assert_string(interact.translations.DungeonRank.deco_usage("+"), usage, strict=True)
    mock_context.Asserter.assert_string(interact.translations.DungeonRank.deco_helper("+"), helper, strict=True)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang", ["en", "pt_BR"])
async def test_dungeonrank_default(interact, mock_context: MockContext, lang: str):
    await mock_context.prepare_context(lang, interact=interact)
    mock_context.invoke_by = "dungeonrank"
    response: Response = await interact.dungeonrank._callback(self=interact, ctx=mock_context, arg="")
    mock_context.Asserter.assert_boolean(response.success, True)
    mock_context.Asserter.assert_string(response.response, "Top ")


async def add_rank_player(bot, name: str, user_id: int, lang: str = "en", **player_data):
    context = MockContext(name, user_id, "channelname", 123456, bot)
    await context.prepare_context(lang)
    return await create_player(context.user, **player_data)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, arg, title, own_rank", Params.dungeonrank_player_order)
async def test_rank_orders_players_and_shows_own_position(
    interact, mock_context: MockContext, lang: str, arg: str, title: str, own_rank: str
):
    await mock_context.prepare_context(lang, interact=interact)
    await create_player(mock_context.user, wins=3, defeats=2, level=7)
    await add_rank_player(interact.bot, "top_wins", 99101, lang=lang, wins=10, level=8)
    await add_rank_player(interact.bot, "middle_wins", 99102, lang=lang, wins=6, level=8)

    response = await interact.dungeonrank._callback(interact, mock_context, arg=arg)

    mock_context.Asserter.assert_boolean(response.success, True)
    mock_context.Asserter.assert_string(response.response, title)
    mock_context.Asserter.assert_string(response.response, "🏆 @top_wins: (10)")
    mock_context.Asserter.assert_string(response.response, "🥈 @middle_wins: (6)")
    mock_context.Asserter.assert_string(response.response, own_rank)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, arg, title", Params.dungeonrank_class_filter)
async def test_class_rank_only_includes_requested_class(
    interact, mock_context: MockContext, lang: str, arg: str, title: str
):
    await mock_context.prepare_context(lang, interact=interact)
    await create_player(mock_context.user, class_="m", level=99)
    await add_rank_player(interact.bot, "warrior_user", 99103, lang=lang, class_="w", level=12)

    response = await interact.dungeonrank._callback(interact, mock_context, arg=arg)

    mock_context.Asserter.assert_boolean(response.success, True)
    mock_context.Asserter.assert_string(response.response, f"Top 1: {title}")
    mock_context.Asserter.assert_string(response.response, "🏆 @warrior_user: (12)")
    assert "@username" not in response.response
    assert "Your rank:" not in response.response


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, title, own_rank, own_winrate", Params.dungeonrank_winrate)
async def test_winrate_rank_preserves_winrate_and_orders_players(
    interact, mock_context: MockContext, lang: str, title: str, own_rank: str, own_winrate: str
):
    await mock_context.prepare_context(lang, interact=interact)
    await create_player(mock_context.user, wins=400, defeats=100)
    await add_rank_player(interact.bot, "rate_low", 99104, lang=lang, wins=300, defeats=200)
    await add_rank_player(interact.bot, "rate_high", 99105, lang=lang, wins=450, defeats=50)

    response = await interact.dungeonrank._callback(interact, mock_context, arg="winrate")

    mock_context.Asserter.assert_boolean(response.success, True)
    mock_context.Asserter.assert_string(response.response, title)
    mock_context.Asserter.assert_string(response.response, "🏆 @rate_high: (90.0)")
    mock_context.Asserter.assert_string(response.response, "🥈 @username: (80.0)")
    mock_context.Asserter.assert_string(response.response, own_rank)
    mock_context.Asserter.assert_string(response.response, own_winrate)
