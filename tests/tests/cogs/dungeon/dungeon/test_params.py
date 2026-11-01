from typing import ClassVar

import pytest


class Params:
    # DungeonLevel
    dungeonlevel_decorators: ClassVar[list] = [
        pytest.param(
            "en",
            "Check dungeon level and stats.",
            "Usage: +dungeonlevel <name>",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Veja o nível e estatísticas da dungeon.",
            "Como usar: +dungeonlevel <nome>",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    dungeonlevel_bot_nick: ClassVar[list] = [
        pytest.param("en", "I cannot check the bot's level.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Não posso verificar o nível do bot.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    dungeonlevel_no_class_chosen: ClassVar[list] = [
        pytest.param(
            "en",
            "you hasn't chosen a subclass yet.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "você ainda não escolheu uma subclasse.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    dungeonlevel_player_not_found: ClassVar[list] = [
        pytest.param("en", "Player @other_user not found.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Jogador @other_user não encontrado.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    dungeonlevel_not_played: ClassVar[list] = [
        pytest.param("en", "you hasn't played yet.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "você ainda não jogou.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    dungeonlevel_user_not_found: ClassVar[list] = [
        pytest.param(
            "en",
            "I couldn't find any user named @missing_user.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Não consegui encontrar nenhum usuário chamado @missing_user.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    dungeonlevel_own_status: ClassVar[list] = [
        pytest.param(
            "en",
            "you: Mercenary | Level 15 | XP 120 | Total 8 | Wins 5 | Defeats 3 | Winrate 62.50%",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "você: Mercenário | Level 15 | XP 120 | Total 8 | Vitórias 5 | Derrotas 3 | Winrate 62.50%",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    dungeonlevel_class_names: ClassVar[list] = [
        pytest.param(
            "en", "w", "M", "A", 30, "Lord", "you", "Wins", "Defeats", marks=pytest.mark.en, id="en-warrior-light"
        ),
        pytest.param(
            "en",
            "w",
            "M",
            "B",
            30,
            "Dark Knight",
            "you",
            "Wins",
            "Defeats",
            marks=pytest.mark.en,
            id="en-warrior-dark",
        ),
        pytest.param(
            "en", "w", "F", "A", 30, "Lady", "you", "Wins", "Defeats", marks=pytest.mark.en, id="en-warrior-female"
        ),
        pytest.param(
            "en",
            "a",
            "M",
            "B",
            60,
            "Twilight of the Gods",
            "you",
            "Wins",
            "Defeats",
            marks=pytest.mark.en,
            id="en-archer-level-60",
        ),
        pytest.param(
            "pt_BR",
            "w",
            "M",
            "A",
            30,
            "Lord",
            "você",
            "Vitórias",
            "Derrotas",
            marks=pytest.mark.pt_BR,
            id="pt-warrior-light",
        ),
        pytest.param(
            "pt_BR",
            "w",
            "M",
            "B",
            30,
            "Cavaleiro das Trevas",
            "você",
            "Vitórias",
            "Derrotas",
            marks=pytest.mark.pt_BR,
            id="pt-warrior-dark",
        ),
        pytest.param(
            "pt_BR",
            "w",
            "F",
            "A",
            30,
            "Lord",
            "você",
            "Vitórias",
            "Derrotas",
            marks=pytest.mark.pt_BR,
            id="pt-warrior-female",
        ),
        pytest.param(
            "pt_BR",
            "a",
            "M",
            "B",
            60,
            "Crepúsculo dos Deuses",
            "você",
            "Vitórias",
            "Derrotas",
            marks=pytest.mark.pt_BR,
            id="pt-archer-level-60",
        ),
    ]

    # DungeonRank
    dungeonrank_decorators: ClassVar[list] = [
        pytest.param(
            "en",
            "Check dungeon ranking.",
            "Usage: +dungeonrank <type>",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Veja o ranking da dungeon.",
            "Como usar: +dungeonrank <tipo>",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    dungeonrank_player_order: ClassVar[list] = [
        pytest.param(
            "en",
            "wins",
            "Top 3: wins",
            "You are in 3th place with 3 wins",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "vitórias",
            "Top 3: vitórias",
            "Você está em 3º lugar com 3 vitórias",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    dungeonrank_class_filter: ClassVar[list] = [
        pytest.param("en", "warrior", "warriors", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "guerreiro", "guerreiros", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    dungeonrank_winrate: ClassVar[list] = [
        pytest.param(
            "en",
            "Winrate winrate:",
            "Your rank: 2",
            "Winrate: 80.00%",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Winrate winrate:",
            "Seu índice: 2",
            "Winrate: 80.00%",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    # EnterDungeon
    enterdungeon_decorators: ClassVar[list] = [
        pytest.param(
            "en",
            "Enter the dungeon, make your choice and gain experience.",
            "Usage: +enterdungeon <choice>",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Entre na dungeon, faça sua escolha e adquira experiência.",
            "Como usar: +enterdungeon <escolha>",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    enterdungeon_class_first: ClassVar[list] = [
        pytest.param(
            "en",
            "Choose an initial class: Warrior, Shieldmaiden, Archer, Archeress, Wizard, Witch. "
            "Choose your light or dark path at level 30.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Escolha uma classe inicial: Guerreiro, Guerreira, Arqueiro, Arqueira, Mago, Maga. "
            "Escolha o caminho da luz ou das trevas no nível 30.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    enterdungeon_initial_class: ClassVar[list] = [
        pytest.param(
            "en",
            "Witch light",
            "m",
            "F",
            "Witch",
            "You chose Witch! 🧙",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Maga luz",
            "m",
            "F",
            "Maga",
            "Você escolheu Maga! 🧙",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    enterdungeon_subclass_options: ClassVar[list] = [
        pytest.param(
            "en",
            "Choose a subclass: Lord or Dark Knight",
            "You ranked up! Now you are Lord",
            "Lord",
            "Dark Knight",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Escolha uma subclasse: Lord ou Cavaleiro das Trevas",
            "Você subiu de classe! Agora você é Lord",
            "Lord",
            "Cavaleiro das Trevas",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    enterdungeon_path_choices: ClassVar[list] = [
        pytest.param("en", "light", "A", "Lord", marks=pytest.mark.en, id="en-light"),
        pytest.param("en", "dark", "B", "Dark Knight", marks=pytest.mark.en, id="en-dark"),
        pytest.param("pt_BR", "luz", "A", "Lord", marks=pytest.mark.pt_BR, id="pt_BR-light"),
        pytest.param("pt_BR", "trevas", "B", "Cavaleiro das Trevas", marks=pytest.mark.pt_BR, id="pt_BR-dark"),
    ]

    enterdungeon_cooldown: ClassVar[list] = [
        pytest.param("en", "Wait", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Aguarde", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    enterdungeon_fake_result: ClassVar[list] = [
        pytest.param("en", "Dungeon is active.", "Dungeon completed.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Dungeon está ativa.", "Dungeon concluída.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    enterdungeon_start_result: ClassVar[list] = [
        pytest.param("en", "A new dungeon.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Uma nova dungeon.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    # FastDungeon
    fastdungeon_decorators: ClassVar[list] = [
        pytest.param(
            "en",
            "Fast dungeon entry.",
            "Usage: +fastdungeon",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Entre na dungeon rapidamente.",
            "Como usar: +fastdungeon",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    fastdungeon_class_first: ClassVar[list] = [
        pytest.param("en", "+ You need to choose a class first.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "+ Você precisa escolher uma classe primeiro.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    fastdungeon_subclass_prompt: ClassVar[list] = [
        pytest.param(
            "en",
            "+ You need to choose a subclass: Lord or Dark Knight",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "+ Você precisa escolher uma subclasse: Lord ou Cavaleiro das Trevas",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    fastdungeon_cooldown: ClassVar[list] = [
        pytest.param("en", "Wait", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Aguarde", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    fastdungeon_fake_result: ClassVar[list] = [
        pytest.param("en", "Fast dungeon completed.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Dungeon rápida concluída.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    dungeon_class_choices: ClassVar[list] = [
        pytest.param(
            "en",
            "Warrior",
            "Shieldmaiden",
            "Lord",
            "Dark Knight",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Guerreiro",
            "Guerreira",
            "Lord",
            "Cavaleiro das Trevas",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    dungeon_resume_outcomes: ClassVar[list] = [
        pytest.param("en", "Victory!", "Defeat!", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Vitória!", "Derrota!", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]
