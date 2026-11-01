from datetime import timedelta

import pytest
import pytest_asyncio

from bot.cogs.dungeon.commands import fastdungeon as fastdungeon_command
from bot.cogs.dungeon.commands.fastdungeon import DungeonFastCmd
from bot.ext import Response
from bot.models.user_extras.player import Player
from tests.helpers.mock_classes import MockContext
from tests.tests.cogs.dungeon.dungeon.helpers import create_player
from tests.tests.cogs.dungeon.dungeon.test_params import Params


@pytest_asyncio.fixture
async def interact(mock_bot):
    return DungeonFastCmd(bot=mock_bot)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, helper, usage", Params.fastdungeon_decorators)
async def test_decorators(interact, mock_context: MockContext, lang: str, helper: str, usage: str):
    await mock_context.prepare_context(lang, interact=interact)
    mock_context.Asserter.assert_string(interact.translations.DungeonFast.deco_usage("+"), usage, strict=True)
    mock_context.Asserter.assert_string(interact.translations.DungeonFast.deco_helper("+"), helper, strict=True)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.fastdungeon_class_first)
async def test_class_first_choice(interact, mock_context: MockContext, lang: str, expected: str):
    await mock_context.prepare_context(lang, interact=interact)
    mock_context.invoke_by = "fastdungeon"
    response: Response = await interact.fastdungeon._callback(self=interact, ctx=mock_context, content="")
    mock_context.Asserter.assert_boolean(response.success, False)
    mock_context.Asserter.assert_string(response.response, expected)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.fastdungeon_subclass_prompt)
async def test_prompt_to_choose_subclass(interact, mock_context: MockContext, lang: str, expected: str):
    await mock_context.prepare_context(lang, interact=interact)
    await create_player(mock_context.user, sub_class="", level=30)

    response = await interact.fastdungeon._callback(interact, mock_context, content="")

    mock_context.Asserter.assert_boolean(response.success, False)
    mock_context.Asserter.assert_string(response.response, expected)


@pytest.mark.asyncio
async def test_subclass_prompt_is_skipped_before_level_30(interact, mock_context: MockContext, monkeypatch):
    await mock_context.prepare_context("en", interact=interact)
    await create_player(mock_context.user, sub_class="", level=29)
    monkeypatch.setattr(interact.TimeTools.Others, "on_cooldown", lambda *args, **kwargs: None)

    def resolve(player, multiplier, lang):
        assert multiplier == 1
        player.wins += 1
        return player, "Dungeon completed."

    monkeypatch.setattr(fastdungeon_command, "resume_dungeon", resolve)
    response = await interact.fastdungeon._callback(interact, mock_context, content="")

    mock_context.Asserter.assert_boolean(response.success, True)
    mock_context.Asserter.assert_string(response.response, "Dungeon completed.")
    player = await Player.get(id=mock_context.user.id)
    assert player.wins == 1


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.fastdungeon_cooldown)
async def test_cooldown(interact, mock_context: MockContext, monkeypatch, lang: str, expected: str):
    await mock_context.prepare_context(lang, interact=interact)
    await create_player(mock_context.user)
    monkeypatch.setattr(interact.TimeTools.Others, "on_cooldown", lambda *args, **kwargs: timedelta(seconds=30))

    response = await interact.fastdungeon._callback(interact, mock_context, content="")

    mock_context.Asserter.assert_boolean(response.success, False)
    mock_context.Asserter.assert_string(response.response, expected)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.fastdungeon_fake_result)
async def test_fast_dungeon_updates_player(interact, mock_context: MockContext, monkeypatch, lang: str, expected: str):
    await mock_context.prepare_context(lang, interact=interact)
    await create_player(mock_context.user)
    monkeypatch.setattr(interact.TimeTools.Others, "on_cooldown", lambda *args, **kwargs: None)

    def resolve(player, multiplier, lang):
        assert multiplier == 1
        player.wins += 1
        player.dungeon = None
        return player, expected

    monkeypatch.setattr(fastdungeon_command, "resume_dungeon", resolve)
    response = await interact.fastdungeon._callback(interact, mock_context, content="")

    mock_context.Asserter.assert_boolean(response.success, True)
    mock_context.Asserter.assert_string(response.response, expected)
    player = await Player.get(id=mock_context.user.id)
    assert player.wins == 1
    assert player.dungeon is None
