from typing import ClassVar

import pytest


class Params:
    decorators: ClassVar[list] = [
        pytest.param(
            "en",
            "Broadcasts an announcement to all channels.",
            "How to use: +announce (all|channel) (message)",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Transmite um anúncio para todos os canais.",
            "Como usar: +announce (all|canal) (mensagem)",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    announce: ClassVar[list] = [
        pytest.param(
            "en",
            "The announcement was successfully broadcasted across all connected channels.",
            "all",
            "Hello everyone",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "O anúncio foi transmitido com sucesso para todos os canais conectados.",
            "all",
            "Olá a todos",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]
