from typing import ClassVar

import pytest


class Params:
    decorators: ClassVar[list] = [
        pytest.param(
            "en",
            "Gives cookies to a user (Dev only).",
            "How to use: +cookie_give (user) (amount)",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Dá cookies para um usuário (Apenas devs).",
            "Como usar: +cookie_give (usuário) (quantidade)",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    cookie_give: ClassVar[list] = [
        pytest.param(
            "en",
            "Successfully gave 10 cookies to @testuser.",
            "testuser",
            10,
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Foram dados 10 cookies para @testuser com sucesso.",
            "testuser",
            10,
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]
