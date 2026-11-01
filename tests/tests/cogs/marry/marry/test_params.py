from typing import ClassVar

import pytest


class Params:
    decorators: ClassVar[list] = [
        pytest.param(
            "en",
            "Marry command help.",
            "Usage: +marry <name>",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Ajuda do comando Marry.",
            "Como usar: +marry <nome>",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    decorators_age: ClassVar[list] = [
        pytest.param(
            "en",
            "Shows a user's marriage history.",
            "Usage: +marryage <name> [marriages/divorces]",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Mostra o histórico de casamentos de um usuário.",
            "Como usar: +marryage <nome> [casamentos/divórcios]",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    no_content: ClassVar[list] = [
        pytest.param(
            "en",
            "Not enough cookies. You need 40 more.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Cookies insuficientes. Você precisa de mais 40.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    yourself: ClassVar[list] = [
        pytest.param(
            "en",
            "You can't marry yourself.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Você não pode se casar consigo mesmo.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    bot_marry: ClassVar[list] = [
        pytest.param(
            "en",
            "You can't marry the bot.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Você não pode se casar com o bot.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    user_not_found: ClassVar[list] = [
        pytest.param(
            "en",
            "User ghost_user not found.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Usuário ghost_user não encontrado.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    bot_marryage: ClassVar[list] = [
        pytest.param(
            "en",
            "You can't check the bot's marriages.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Você não pode checar os casamentos do bot.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    not_married: ClassVar[list] = [
        pytest.param(
            "en",
            "@username never married or has no active marriage.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "@username nunca se casou ou não tem casamento ativo.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    married: ClassVar[list] = [
        pytest.param(
            "en",
            "@username married @some_user_1",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "@username casou com @some_user_1 há ",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    divorces: ClassVar[list] = [
        pytest.param(
            "en",
            "@username divorced @some_user_1 ",
            "Divorce requested by @username",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "@username se divorciou de @some_user_1",
            "Divórcio pedido por @username",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    no_divorces: ClassVar[list] = [
        pytest.param(
            "en",
            "@username has no divorces.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "@username não tem divórcios.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    invalid_option: ClassVar[list] = [
        pytest.param(
            "en",
            'Invalid option "banana". Use "marriages" or "divorces".',
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            'Opção "banana" inválida. Use "casamentos" ou "divórcios".',
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    divorce_decorators: ClassVar[list] = [
        pytest.param("en", "Divorce command help.", "Usage: +divorce <name>", marks=pytest.mark.en, id="en"),
        pytest.param(
            "pt_BR", "Ajuda do comando Divorce.", "Como usar: +divorce <nome>", marks=pytest.mark.pt_BR, id="pt_BR"
        ),
    ]

    divorce_bot: ClassVar[list] = [
        pytest.param("en", "You can't divorce the bot.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Você não pode se divorciar do bot.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    divorce_yourself: ClassVar[list] = [
        pytest.param("en", "You can't divorce yourself.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Você não pode se divorciar de si mesmo.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    divorce_not_married: ClassVar[list] = [
        pytest.param("en", "You are not married.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Você não está casado.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    divorce_user_not_found: ClassVar[list] = [
        pytest.param("en", "User @ghost_user not found.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Usuário @ghost_user não encontrado.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    divorce_wrong_person: ClassVar[list] = [
        pytest.param("en", "You are not married to @other.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Você não está casado com @other.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    divorce_success: ClassVar[list] = [
        pytest.param("en", "You divorced @partner.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Você se divorciou de @partner.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]
