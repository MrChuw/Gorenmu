from datetime import timedelta

import pytest
import pytest_asyncio

from bot.cogs.dungeon.commands.enterdungeon import EnterDungeonCmd
from bot.cogs.dungeon.dados import classe
from bot.ext import Response
from bot.models.user_extras.player import Player
from tests.helpers.mock_classes import MockContext
from tests.tests.cogs.dungeon.dungeon.helpers import create_player
from tests.tests.cogs.dungeon.dungeon.test_params import Params


@pytest_asyncio.fixture
async def interact(mock_bot):
    return EnterDungeonCmd(bot=mock_bot)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, helper, usage", Params.enterdungeon_decorators)
async def test_decorators(interact, mock_context: MockContext, lang: str, helper: str, usage: str):
    await mock_context.prepare_context(lang, interact=interact)
    mock_context.Asserter.assert_string(interact.translations.DungeonEnter.deco_usage("+"), usage, strict=True)
    mock_context.Asserter.assert_string(interact.translations.DungeonEnter.deco_helper("+"), helper, strict=True)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.enterdungeon_class_first)
async def test_class_first_choice(interact, mock_context: MockContext, lang: str, expected: str):
    await mock_context.prepare_context(lang, interact=interact)
    mock_context.invoke_by = "enterdungeon"
    response: Response = await interact.enterdungeon._callback(self=interact, ctx=mock_context, content="")
    mock_context.Asserter.assert_boolean(response.success, False)
    mock_context.Asserter.assert_string(response.response, expected)


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "lang, class_choice, expected_class, expected_gender, expected_name, expected_response",
    Params.enterdungeon_initial_class,
)
async def test_create_player_by_choosing_class(
    interact,
    mock_context: MockContext,
    monkeypatch,
    lang: str,
    class_choice: str,
    expected_class: str,
    expected_gender: str,
    expected_name: str,
    expected_response: str,
):
    await mock_context.prepare_context(lang, interact=interact)
    monkeypatch.setattr(classe, "generate_dungeon", lambda lang="en": ({"quote": "Dungeon begins."}, 3))

    response = await interact.enterdungeon._callback(interact, mock_context, content=class_choice)

    mock_context.Asserter.assert_boolean(response.success, True)
    mock_context.Asserter.assert_string(response.response, expected_response)
    player = await Player.get(id=mock_context.user.id)
    assert player.class_ == expected_class
    assert player.gender == expected_gender
    assert player.dungeon == 3
    assert player.sub_class == ""
    assert expected_name in response.response


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.enterdungeon_class_first)
async def test_invalid_class_does_not_create_player(interact, mock_context: MockContext, lang: str, expected: str):
    await mock_context.prepare_context(lang, interact=interact)

    response = await interact.enterdungeon._callback(interact, mock_context, content="invalid class")

    mock_context.Asserter.assert_boolean(response.success, False)
    mock_context.Asserter.assert_string(response.response, expected)
    assert await mock_context.user.player == []


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "lang, choose_message, _rank_message, _light_choice, _dark_choice", Params.enterdungeon_subclass_options
)
async def test_prompt_to_choose_subclass(
    interact,
    mock_context: MockContext,
    lang: str,
    choose_message: str,
    _rank_message: str,
    _light_choice: str,
    _dark_choice: str,
):
    await mock_context.prepare_context(lang, interact=interact)
    await create_player(mock_context.user, sub_class="", dungeon=1, level=30)

    response = await interact.enterdungeon._callback(interact, mock_context, content="not a subclass")

    mock_context.Asserter.assert_boolean(response.success, False)
    mock_context.Asserter.assert_string(response.response, choose_message)


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "lang, _choose_message, rank_message, subclass_choice, _dark_choice", Params.enterdungeon_subclass_options
)
async def test_choose_subclass(
    interact,
    mock_context: MockContext,
    lang: str,
    _choose_message: str,
    rank_message: str,
    subclass_choice: str,
    _dark_choice: str,
):
    await mock_context.prepare_context(lang, interact=interact)
    await create_player(mock_context.user, sub_class="", dungeon=1, level=30)

    response = await interact.enterdungeon._callback(interact, mock_context, content=subclass_choice)

    mock_context.Asserter.assert_boolean(response.success, True)
    mock_context.Asserter.assert_string(response.response, rank_message)
    player = (await mock_context.user.player)[0]
    assert player.sub_class == "A"


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, path, expected_subclass, expected_name", Params.enterdungeon_path_choices)
async def test_choose_subclass_by_path_alias(
    interact,
    mock_context: MockContext,
    lang: str,
    path: str,
    expected_subclass: str,
    expected_name: str,
):
    await mock_context.prepare_context(lang, interact=interact)
    await create_player(mock_context.user, sub_class="", dungeon=1, level=30)

    response = await interact.enterdungeon._callback(interact, mock_context, content=path)

    mock_context.Asserter.assert_boolean(response.success, True)
    mock_context.Asserter.assert_string(response.response, expected_name)
    player = await Player.get(id=mock_context.user.id)
    assert player.sub_class == expected_subclass


@pytest.mark.asyncio
async def test_subclass_prompt_is_skipped_before_level_30(interact, mock_context: MockContext, monkeypatch):
    await mock_context.prepare_context("en", interact=interact)
    await create_player(mock_context.user, sub_class="", dungeon=2, level=29)
    monkeypatch.setattr(
        classe, "generate_dungeon", lambda dungeon, lang="en": ({"quote": "Current dungeon encounter."}, dungeon)
    )

    response = await interact.enterdungeon._callback(interact, mock_context, content="")

    mock_context.Asserter.assert_boolean(response.success, True)
    mock_context.Asserter.assert_string(response.response, "Current dungeon encounter.")


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, active_message, _completed_message", Params.enterdungeon_fake_result)
async def test_show_current_dungeon(
    interact, mock_context: MockContext, monkeypatch, lang: str, active_message: str, _completed_message: str
):
    await mock_context.prepare_context(lang, interact=interact)
    await create_player(mock_context.user, dungeon=2)
    monkeypatch.setattr(classe, "generate_dungeon", lambda dungeon, lang="en": ({"quote": active_message}, 2))

    response = await interact.enterdungeon._callback(interact, mock_context, content="")

    mock_context.Asserter.assert_boolean(response.success, True)
    mock_context.Asserter.assert_string(response.response, active_message)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, _active_message, completed_message", Params.enterdungeon_fake_result)
async def test_resolve_current_dungeon_choice(
    interact, mock_context: MockContext, monkeypatch, lang: str, _active_message: str, completed_message: str
):
    await mock_context.prepare_context(lang, interact=interact)
    await create_player(mock_context.user, dungeon=2)

    def resolve(player, choice, multiplier, lang):
        assert choice == "2"
        assert multiplier == 1
        player.wins += 1
        player.dungeon = None
        return player, completed_message

    monkeypatch.setattr(classe, "resume_dungeon", resolve)
    response = await interact.enterdungeon._callback(interact, mock_context, content="2 continue")

    mock_context.Asserter.assert_boolean(response.success, True)
    mock_context.Asserter.assert_string(response.response, completed_message)
    player = await Player.get(id=mock_context.user.id)
    assert player.wins == 1
    assert player.dungeon is None


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.enterdungeon_start_result)
async def test_start_dungeon_when_ready(interact, mock_context: MockContext, monkeypatch, lang: str, expected: str):
    await mock_context.prepare_context(lang, interact=interact)
    await create_player(mock_context.user)
    monkeypatch.setattr(interact.TimeTools.Others, "on_cooldown", lambda *args, **kwargs: None)
    monkeypatch.setattr(classe, "generate_dungeon", lambda lang="en": ({"quote": expected}, 4))

    response = await interact.enterdungeon._callback(interact, mock_context, content="")

    mock_context.Asserter.assert_boolean(response.success, True)
    mock_context.Asserter.assert_string(response.response, expected)
    player = (await mock_context.user.player)[0]
    assert player.dungeon == 4


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected", Params.enterdungeon_cooldown)
async def test_cooldown_is_reported_as_failure(
    interact, mock_context: MockContext, monkeypatch, lang: str, expected: str
):
    await mock_context.prepare_context(lang, interact=interact)
    await create_player(mock_context.user)
    monkeypatch.setattr(interact.TimeTools.Others, "on_cooldown", lambda *args, **kwargs: timedelta(seconds=30))

    response = await interact.enterdungeon._callback(interact, mock_context, content="")

    mock_context.Asserter.assert_boolean(response.success, False)
    mock_context.Asserter.assert_string(response.response, expected)
