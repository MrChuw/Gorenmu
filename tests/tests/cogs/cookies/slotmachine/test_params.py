from typing import ClassVar

import pytest


class Params:
    decorators: ClassVar[list] = [
        pytest.param(
            "en",
            "Bet your daily cookie for a chance to win more.",
            "To use: +cookie slotmachine (all can be used to bet all unclaimed cookies quickly)",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Aposte seus cookies para tentar ganhar mais.",
            "Para usar: +cookie slotmachine "
            "(all pode ser usado para apostar todos os cookies não coletados rapidamente)",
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

    negative_amount: ClassVar[list] = [
        pytest.param(
            "en",
            "You can't bet -3 cookies. The minimum bet is 1 cookie.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Você não pode apostar -3 cookies. A aposta mínima é 1 cookie.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    not_enough_cookies: ClassVar[list] = [
        pytest.param(
            "en",
            "you are trying to bet 10 but you only have 4 unredeemed cookies.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "você está tentando apostar 10 mas só tem 4 cookies não resgatados.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    bunch_unredeemed_one: ClassVar[list] = [
        pytest.param(
            "en",
            " You have used 1 unredeemed cookie(s) and lost everything. ",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            " Você usou 1 cookie(s) não resgatado(s) e perdeu tudo.  PoroSad",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    bunch_unredeemed_all: ClassVar[list] = [
        pytest.param(
            "en",
            " You have used all 5 unredeemed cookie(s) and lost everything. The next one is available in 6 hours.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            " Você usou all 5 cookie(s) não resgatado(s) e perdeu tudo. O próximo está disponível em 6 horas. PoroSad",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    bunch_unredeemed_one_win_3: ClassVar[list] = [
        pytest.param(
            "en",
            "[ 🍍 | 🍌 | 🍌 | 🍉 | 🍓 ] You have used 1 unredeemed cookie(s) and earned 3 cookies. ",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "[ 🍍 | 🍌 | 🍌 | 🍉 | 🍓 ] Você usou 1 cookie(s) não resgatado(s) e ganhou 3 cookies.  PogChamp",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    bunch_unredeemed_one_win_6: ClassVar[list] = [
        pytest.param(
            "en",
            "[ 🥑 | 🍋 | 🍋 | 🍋 | 🍉 ] You have used 1 unredeemed cookie(s) and earned 6 cookies. ",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "[ 🥑 | 🍋 | 🍋 | 🍋 | 🍉 ] Você usou 1 cookie(s) não resgatado(s) e ganhou 6 cookies.  PogChamp",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    bunch_unredeemed_one_win_12: ClassVar[list] = [
        pytest.param(
            "en",
            "[ 🍓 | 🍓 | 🍓 | 🍓 | 🍇 ] You have used 1 unredeemed cookie(s) and earned 12 cookies. ",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "[ 🍓 | 🍓 | 🍓 | 🍓 | 🍇 ] Você usou 1 cookie(s) não resgatado(s) e ganhou 12 cookies.  PogChamp",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    bunch_unredeemed_one_win_30: ClassVar[list] = [
        pytest.param(
            "en",
            "[ 🍇 | 🍇 | 🍇 | 🍇 | 🍇 ] You have used 1 unredeemed cookie(s) and earned 30 cookies. ",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "[ 🍇 | 🍇 | 🍇 | 🍇 | 🍇 ] Você usou 1 cookie(s) não resgatado(s) e ganhou 30 cookies.  PogChamp",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    bunch_unredeemed_one_win_3_emotes: ClassVar[list] = [
        pytest.param(
            "en",
            "[ ppL | ppL | chuw | catJAM | 🍌 ] You have used 1 unredeemed cookie(s) and earned 3 cookies.  PogChamp",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "[ ppL | ppL | chuw | catJAM | 🍌 ] Você usou 1 cookie(s) não resgatado(s) e ganhou 3 cookies.  PogChamp",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    bunch_unredeemed_one_win_6_emotes: ClassVar[list] = [
        pytest.param(
            "en",
            "[ papaoRun | papaoRun | papaoRun | 🥔 | COPIUM ] "  # NOQA
            "You have used 1 unredeemed cookie(s) and earned 6 cookies.  PogChamp",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "[ papaoRun | papaoRun | papaoRun | 🥔 | COPIUM ] "  # NOQA
            "Você usou 1 cookie(s) não resgatado(s) e ganhou 6 cookies.  PogChamp",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    bunch_unredeemed_one_win_12_emotes: ClassVar[list] = [
        pytest.param(
            "en",
            "[ GIGACHAD | GIGACHAD | GIGACHAD | GIGACHAD | NOOOO ] "  # NOQA
            "You have used 1 unredeemed cookie(s) and earned 12 cookies.  PogChamp",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "[ GIGACHAD | GIGACHAD | GIGACHAD | GIGACHAD | NOOOO ] "  # NOQA
            "Você usou 1 cookie(s) não resgatado(s) e ganhou 12 cookies.  PogChamp",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    bunch_unredeemed_one_win_30_emotes: ClassVar[list] = [
        pytest.param(
            "en",
            "[ papaoRun | papaoRun | papaoRun | papaoRun | papaoRun ] "  # NOQA
            "You have used 1 unredeemed cookie(s) and earned 30 cookies.  PogChamp",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "[ papaoRun | papaoRun | papaoRun | papaoRun | papaoRun ] "  # NOQA
            "Você usou 1 cookie(s) não resgatado(s) e ganhou 30 cookies.  PogChamp",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]
