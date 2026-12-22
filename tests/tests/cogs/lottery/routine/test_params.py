from __future__ import annotations

from typing import ClassVar


class Params:
    remind_message: ClassVar[list[tuple[str, str]]] = [
        ("en", "You won 50 cookies in the lottery! The winning tickets were: 1, 2"),
        ("pt_BR", "Você ganhou 50 cookies na lotérica! Os tickets ganhadores foram: 1, 2"),
    ]
