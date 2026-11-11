from typing import ClassVar

import pytest


class Params:
    decorators: ClassVar[list] = [
        pytest.param(
            "en",
            "Used to create or check bets.",
            "To use: +bet <numbers you want to bet>",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Usado para criar ou verificar apostas.",
            "Para usar: +bet <números que você quer apostar>",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    lottery_lock: ClassVar[list] = [
        pytest.param(
            "en",
            "Sorry, the lottery is closed while the results are being computed.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Desculpe, a lotérica está fechada enquanto os resultados estão sendo computados.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    not_enough_cookies: ClassVar[list] = [
        pytest.param(
            "en",
            "You don't have enough cookies to place a bet. The number of cookies you need is 5",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Você não tem cookies suficientes para fazer uma aposta. A quantidade de cookies que vc precisa é 5",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    only_numbers: ClassVar[list] = [
        pytest.param("en", "Only send numbers from 1 to 60.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Envie apenas números de 1 a 60.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    duplicate_numbers: ClassVar[list] = [
        pytest.param("en", "Please choose non-duplicate numbers.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Por favor, escolha números não repetidos.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    minimum_bet: ClassVar[list] = [
        pytest.param("en", "Please choose at least 3 numbers.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Por favor, escolha no mínimo 3 números.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    too_much_numbers: ClassVar[list] = [
        pytest.param("en", "You cannot bet on more than 15 numbers.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Você não pode apostar em mais de 15 números.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    unexpected_error: ClassVar[list] = [
        pytest.param(
            "en",
            "An unexpected error occurred. Please report it to @dev_name on whispers.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Ocorreu um erro inesperado. Por favor, reporte-o para @dev_name nos whispers.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    bet_place: ClassVar[list] = [
        pytest.param(
            "en",
            "The bet has been placed with the numbers 1 2 3 4 5 6 and a value of 5 cookies. (ID: 1)",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "A aposta foi criada com os números 1 2 3 4 5 6 e o valor de 5 cookies. (ID: 1)",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    bet_place_tiered: ClassVar[list] = [
        pytest.param(
            "en",
            "The bet has been placed with the numbers 1 2 3 4 5 6 7 and a value of 11 cookies. (ID: 1)",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "A aposta foi criada com os números 1 2 3 4 5 6 7 e o valor de 11 cookies. (ID: 1)",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]
