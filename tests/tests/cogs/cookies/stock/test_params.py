from typing import ClassVar

import pytest


class Params:
    decorators: ClassVar[list] = [
        pytest.param(
            "en",
            "Stock your daily cookie.",
            "To use: +cookie stock (all)",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Estoque seus cookies diários para usar depois.",
            "Para usar: +cookie stock (all)",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    on_cooldown: ClassVar[list] = [
        pytest.param(
            "en",
            r"You're still on cooldown, wait \d+\.\d{2} seconds until the next batch! ⌛",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            r"Você ainda está em cooldown, espere \d+\.\d{2} segundos até o próximo lote! ⌛",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    no_content: ClassVar[list] = [
        pytest.param("en", "you stocked 1 cookies 🍪.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "você estocou 1 cookies 🍪.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    all: ClassVar[list] = [
        pytest.param(
            "en",
            "you stocked 4 cookies 🍪, the next one comes out in 6h.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "você estocou 4 cookies 🍪, o próximo sai em 6h.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    with_amount: ClassVar[list] = [
        pytest.param("en", "you stocked 1 cookies 🍪.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "você estocou 1 cookies 🍪.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    with_exact_amount: ClassVar[list] = [
        pytest.param(
            "en",
            "you stocked 4 cookies 🍪, the next one comes out in 6h.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "você estocou 4 cookies 🍪, o próximo sai em 6h.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    not_enough_cookies: ClassVar[list] = [
        pytest.param("en", "you can only stock 4 🍪.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "você só pode estocar 4.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    negative_amount: ClassVar[list] = [
        pytest.param(
            "en",
            "you can't stock -5 cookies. The minimum is 1 cookie.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "você não pode estocar -5 cookies. O mínimo é 1 cookie.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]
