import json
import re

import pytest

from bot.cogs.dungeon.dados import classe
from tests.tests.cogs.dungeon.dungeon.helpers import create_player
from tests.tests.cogs.dungeon.dungeon.test_params import Params


@pytest.mark.parametrize("lang, warrior, shieldmaiden, light_choice, dark_choice", Params.dungeon_class_choices)
def test_class_options_and_case_insensitive_class_choice(
    lang: str, warrior: str, shieldmaiden: str, light_choice: str, dark_choice: str
):
    options = classe.options_class(lang=lang)

    assert options[warrior] == {"class_": "w", "gender": "M"}
    assert options[shieldmaiden] == {"class_": "w", "gender": "F"}
    assert classe.choose_class(warrior.swapcase(), lang=lang) == {"class_": "w", "gender": "M"}
    assert classe.choose_class("not a class", lang=lang) is None


@pytest.mark.parametrize("lang, _warrior, _shieldmaiden, light_choice, dark_choice", Params.dungeon_class_choices)
def test_subclass_options_and_choice(lang: str, _warrior: str, _shieldmaiden: str, light_choice: str, dark_choice: str):
    assert classe.options_sub_class("w", "M", lang=lang) == (light_choice, dark_choice)
    assert classe.choose_sub_class(light_choice.lower(), "w", "M", lang=lang) == "A"
    assert classe.choose_sub_class(dark_choice.lower(), "w", "M", lang=lang) == "B"
    assert classe.choose_sub_class("not a subclass", "w", "M", lang=lang) is None


@pytest.mark.parametrize("lang", ["en", "pt_BR"])
def test_subclass_path_aliases_support_both_languages(lang: str):
    for light in ("light", "luz", "claro"):
        assert classe.choose_sub_class(light, "w", "M", lang=lang) == "A"
    for dark in ("dark", "trevas", "escuro"):
        assert classe.choose_sub_class(dark, "w", "M", lang=lang) == "B"


def test_english_dungeon_data_is_complete_english():
    filename = classe.FILENAME_DUNGEON.format(lang="en")
    with open(filename, encoding="utf-8") as file:
        dungeons = [json.loads(line) for line in file if line.strip()]

    assert len(dungeons) == 43
    content = " ".join(
        text
        for dungeon in dungeons
        for value in dungeon.values()
        for text in ([value] if isinstance(value, str) else value.values())
        if isinstance(text, str)
    )
    assert re.search(r"\b(você|vocês|não|para|encontra|dungeon está)\b", content, re.IGNORECASE) is None


@pytest.mark.parametrize("lang", ["en", "pt_BR"])
def test_generate_dungeon_uses_requested_index(lang: str):
    dungeon, index = classe.generate_dungeon(dungeon=0, lang=lang)

    assert index == 0
    assert dungeon["quote"]
    assert {"1", "2"} <= dungeon.keys()


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, action_prefix", [("en", "You decide to "), ("pt_BR", "Você decide ")])
async def test_resume_dungeon_can_render_every_dungeon_choice(mock_context, monkeypatch, lang: str, action_prefix: str):
    await mock_context.prepare_context(lang)
    player = await create_player(mock_context.user)
    monkeypatch.setattr(classe.random, "choices", lambda *args, **kwargs: ["win"])
    monkeypatch.setattr(classe.random, "choice", lambda options: "1")
    monkeypatch.setattr(classe.random, "randint", lambda minimum, maximum: 50)

    with open(classe.FILENAME_DUNGEON.format(lang=classe._data_lang(lang)), encoding="utf-8") as file:
        dungeon_count = sum(1 for line in file if line.strip())

    for index in range(dungeon_count):
        player.dungeon = index
        _, response = classe.resume_dungeon(player, lang=lang)
        assert action_prefix in response
        assert '"+ed' not in response
        assert '{ "choice' not in response


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, win_text, _loss_text", Params.dungeon_resume_outcomes)
async def test_resume_dungeon_win_applies_xp_and_resets_dungeon(
    mock_context, monkeypatch, lang: str, win_text: str, _loss_text: str
):
    await mock_context.prepare_context(lang)
    player = await create_player(mock_context.user, dungeon=0)
    monkeypatch.setattr(classe, "generate_dungeon", lambda dungeon, lang="en": ({"1": {"win": win_text}}, 0))
    monkeypatch.setattr(classe.random, "choices", lambda *args, **kwargs: ["win"])
    monkeypatch.setattr(classe.random, "randint", lambda minimum, maximum: 50)

    result_player, response = classe.resume_dungeon(player, choice="1", multiplier=2, lang=lang)

    assert result_player is player
    assert player.wins == 1
    assert player.defeats == 0
    assert player.xp == 106
    assert not player.dungeon
    assert response == f"{win_text} +106 XP."


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, _win_text, loss_text", Params.dungeon_resume_outcomes)
async def test_resume_dungeon_loss_records_defeat_without_xp(
    mock_context, monkeypatch, lang: str, _win_text: str, loss_text: str
):
    await mock_context.prepare_context(lang)
    player = await create_player(mock_context.user, dungeon=0, xp=40)
    monkeypatch.setattr(classe, "generate_dungeon", lambda dungeon, lang="en": ({"2": {"lose": loss_text}}, 0))
    monkeypatch.setattr(classe.random, "choices", lambda *args, **kwargs: ["lose"])

    result_player, response = classe.resume_dungeon(player, choice="2", lang=lang)

    assert result_player is player
    assert player.wins == 0
    assert player.defeats == 1
    assert player.xp == 40
    assert not player.dungeon
    assert response == f"{loss_text} 0 XP"


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "lang, quote, expected_action, outcome_text, expected_level",
    [
        (
            "en",
            'A scroll appears. "+ed 1" to read it or "+ed 2" to leave',
            "You decide to read it",
            "You find a clue!",
            "and reached level 2",
        ),
        (
            "pt_BR",
            'Um pergaminho aparece. "+ed 1" para ler ou "+ed 2" para sair',
            "Você decide ler",
            "Você encontra uma pista!",
            "e alcançou o nível 2",
        ),
    ],
)
async def test_resume_dungeon_localizes_random_choice_and_level_up(
    mock_context,
    monkeypatch,
    lang: str,
    quote: str,
    expected_action: str,
    outcome_text: str,
    expected_level: str,
):
    await mock_context.prepare_context(lang)
    player = await create_player(mock_context.user, dungeon=0, xp=74)
    dungeon = {"quote": quote, "1": {"win": outcome_text}, "2": {"win": "You leave."}}
    monkeypatch.setattr(classe, "generate_dungeon", lambda _dungeon, lang="en": (dungeon, 0))
    monkeypatch.setattr(classe.random, "choices", lambda *args, **kwargs: ["win"])
    monkeypatch.setattr(classe.random, "choice", lambda options: "1")
    monkeypatch.setattr(classe.random, "randint", lambda minimum, maximum: 50)

    result_player, response = classe.resume_dungeon(player, lang=lang)

    assert result_player is player
    assert player.level == 2
    quote_intro = quote.split('"+ed 1"')[0].strip()
    assert response == f"{quote_intro} {expected_action}. {outcome_text} +53 XP. {expected_level} ⬆"


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "lang, expected_level_text, expected_path_text",
    [
        ("en", "reached level 30", "can become"),
        ("pt_BR", "alcançou o nível 30", "pode se tornar"),
    ],
)
async def test_resume_dungeon_localizes_level_30_path_prompt(
    mock_context, monkeypatch, lang: str, expected_level_text: str, expected_path_text: str
):
    await mock_context.prepare_context(lang)
    player = await create_player(mock_context.user, dungeon=0, level=29, xp=13639)
    monkeypatch.setattr(
        classe,
        "generate_dungeon",
        lambda _dungeon, lang="en": ({"1": {"win": "Dungeon cleared!"}}, 0),
    )
    monkeypatch.setattr(classe.random, "choices", lambda *args, **kwargs: ["win"])
    monkeypatch.setattr(classe.random, "randint", lambda minimum, maximum: 50)

    _, response = classe.resume_dungeon(player, choice="1", lang=lang)
    light, dark = classe.options_sub_class("w", "M", lang=lang)

    assert player.level == 30
    assert player.sub_class == ""
    assert expected_level_text in response
    assert expected_path_text in response
    assert light in response
    assert dark in response
