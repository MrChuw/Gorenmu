import json
import random

from bot.models.user_extras.player import Player

FILENAME_DUNGEON = "bot/cogs/dungeon/dados/dungeons_{lang}.jsonl"
FILENAME_CLASS = "bot/cogs/dungeon/dados/classes_{lang}.json"
FILENAME_DUNGEONRANK = "bot/cogs/dungeon/dados/dungeonrank_{lang}.json"


def _data_lang(lang: str) -> str:
    return "pt" if lang.lower().startswith("pt") else lang


def load_dungeonrank(lang: str = "en") -> dict:
    with open(FILENAME_DUNGEONRANK.format(lang=_data_lang(lang)), encoding="utf-8") as file:
        return json.load(file)


dungeonrank_dict = load_dungeonrank("en")


def create_classes(lang: str) -> dict:
    with open(FILENAME_CLASS.format(lang=_data_lang(lang)), encoding="utf-8") as file:
        return json.load(file)


classes = {}


def generate_dungeon(dungeon: int | None = None, lang: str = "en") -> tuple[dict, int]:
    with open(FILENAME_DUNGEON.format(lang=_data_lang(lang)), encoding="utf-8") as file:
        dungeons = [json.loads(line) for line in file if line.strip()]
    dungeon = int(dungeon) if dungeon is not None else random.randint(0, len(dungeons) - 1)
    return dungeons[dungeon], dungeon


def _progression_phrases(lang: str) -> dict[str, str]:
    if _data_lang(lang) == "pt":
        return {
            "level_reached": ", alcançou o nível",
            "level_up": " e alcançou o nível",
            "can_become": " e pode se tornar {light} ou {dark}!",
            "became": " e se tornou {class_name}",
        }
    return {
        "level_reached": ", reached level",
        "level_up": " and reached level",
        "can_become": " and can become {light} or {dark}!",
        "became": " and became {class_name}",
    }


def resume_dungeon(
    player: Player, choice: str | None = None, multiplier: int = 1, lang: str = "en"
) -> tuple[Player, str]:
    d = generate_dungeon(player.dungeon, lang=lang)[0]
    phrases = _progression_phrases(lang)
    result = random.choices(["win", "lose"], weights=(0.90, 0.10), k=1)[0]
    if not choice:
        choice = random.choice(["1", "2"])
        quote = d["quote"]
        quote, options = quote.split('"+ed 1"', maxsplit=1)
        first_option, second_option = options.split('"+ed 2"', maxsplit=1)
        separator = " ou " if _data_lang(lang) == "pt" else " or "
        if separator not in first_option:
            msg = f"Dungeon choice text must include the localized separator {separator.strip()!r}."
            raise ValueError(msg)
        first_option = first_option.rsplit(separator, maxsplit=1)[0].strip()
        selected_option = first_option if choice == "1" else second_option.strip()
        if _data_lang(lang) == "pt":
            selected_option = selected_option.removeprefix("para ").strip()
            action = f"Você decide {selected_option}"
        else:
            selected_option = selected_option.removeprefix("to ").strip()
            action = f"You decide to {selected_option}"
        response = f"{quote.rstrip()} {action}. "
        response += d[choice][result]
    else:
        response = d[choice][result]
    if result == "win":
        player.wins += 1
        gained = (random.randint(50, 75) + 3 * player.level) * multiplier
        player.xp += gained
        response += f" +{gained} XP."
        if player.xp > 100 * player.level + 25 * sum(range(1, player.level + 1)):
            player.level += +1
            if player.level % 10 == 0 and player.level < 70:
                response += f"{phrases['level_reached']} {player.level} ⬆"
                if player.level == 30:
                    op1, op2 = options_sub_class(player.class_, player.gender, lang=lang)
                    player.sub_class = ""
                    response += phrases["can_become"].format(light=op1, dark=op2)
                else:
                    lvl = player.level // 10 if player.level < 60 else 7
                    cls = create_classes(lang=lang)
                    if lvl in cls[player.class_][player.gender][player.sub_class]:
                        c = cls[player.class_][player.gender][player.sub_class][lvl]
                        response += phrases["became"].format(class_name=c)
            else:
                response += f"{phrases['level_up']} {player.level} ⬆"
    else:
        player.defeats += 1
        response += " 0 XP"
    player.dungeon = 0
    return player, response


def options_class(lang: str = "en") -> dict:
    initial_classes = {}
    cls = create_classes(lang=lang)
    for class_, c in cls.items():
        initial_classes[c["M"]["A"][0]] = {"class_": class_, "gender": "M"}
        initial_classes[c["F"]["A"][0]] = {"class_": class_, "gender": "F"}
    return initial_classes


def options_sub_class(class_: str, gender: str, lang: str = "en") -> tuple[str, str]:
    cls = create_classes(lang=lang)
    option_a = cls[class_][gender]["A"][3]
    option_b = cls[class_][gender]["B"][3]
    return option_a, option_b


def choose_class(choice: str, lang: str = "en") -> dict | None:
    options = options_class(lang=lang)
    for option, values in options.items():
        if choice.lower() == option.lower():
            return values


def choose_sub_class(choice: str, class_: str, gender: str, lang: str = "en") -> str | None:
    path_choice = choice.strip().lower()
    if path_choice in {"light", "luz", "claro"}:
        return "A"
    if path_choice in {"dark", "trevas", "escuro"}:
        return "B"

    options = options_sub_class(class_, gender, lang=lang)
    if choice == options[0].lower():
        return "A"
    if choice == options[1].lower():
        return "B"
