from typing import ClassVar

import pytest


class Params:
    decorators: ClassVar[list] = [
        pytest.param(
            "en",
            "Used to manage your lottery bets.",
            "To use: +lottery <option>",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Usado para gerenciar suas apostas da lotérica.",
            "Para usar: +lottery <opção>",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    check_decorators: ClassVar[list] = [
        pytest.param(
            "en",
            "Used to list your current or past lottery bets.",
            "To use: +lottery check [old|current]",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Usado para listar suas apostas atuais ou antigas da lotérica.",
            "Para usar: +lottery check [old|current]",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    ticket_decorators: ClassVar[list] = [
        pytest.param(
            "en",
            "Used to check the details of one lottery ticket by its ID.",
            "To use: +lottery ticket <ID>",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Usado para verificar os detalhes de um ticket da lotérica pelo ID.",
            "Para usar: +lottery ticket <ID>",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    invalid_option: ClassVar[list] = [
        pytest.param(
            "en",
            'Unknown option. The lottery options are: "bet" (place a bet), "check" (consult your bets) '
            'or "ticket <ID>" (check a specific ticket).',
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            'Opção desconhecida. As opções da lotérica são: "bet" (fazer uma aposta), "check" (consultar suas '
            'apostas) ou "ticket <ID>" (verificar um ticket específico).',
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    invalid_scope: ClassVar[list] = [
        pytest.param(
            "en",
            'Invalid option. Use "old" to consult your past bets or "current" for your active bets.',
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            'Opção inválida. Use "old" (velhas/passadas) para consultar suas apostas passadas ou '
            '"current" (atuais/novas) para suas apostas ativas.',
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    no_old_bets_found: ClassVar[list] = [
        pytest.param("en", "You don't have any past/closed bets.", marks=pytest.mark.en, id="en"),
        pytest.param(
            "pt_BR",
            "Você não possui nenhuma aposta passada/fechada.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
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

    check_old_empty: ClassVar[list] = [
        pytest.param("en", "old", "You don't have any past/closed bets.", marks=pytest.mark.en, id="en"),
        pytest.param(
            "pt_BR",
            "velhas",
            "Você não possui nenhuma aposta passada/fechada.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    old_bets: ClassVar[list] = [
        pytest.param(
            "en",
            "old",
            "Your past bets are: 1, 2, with a total value of 10.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "velhas",
            "Suas apostas passadas são: 1, 2, com o valor total de 10.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    no_active_bets_found: ClassVar[list] = [
        pytest.param(
            "en",
            "You don't have any active bets in the current round.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Você não possui nenhuma aposta ativa na rodada atual.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    active_bets: ClassVar[list] = [
        pytest.param(
            "en",
            "Your current bets are: 1, 2, with a total value of 10.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "Suas apostas atuais são: 1, 2, com o valor total de 10.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    check_current: ClassVar[list] = [
        pytest.param(
            "en",
            "current",
            "Your current bets are: 1, 2, with a total value of 10.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "atuais",
            "Suas apostas atuais são: 1, 2, com o valor total de 10.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    no_bet_id: ClassVar[list] = [
        pytest.param("en", "You don't have any bet with this ID.", marks=pytest.mark.en, id="en"),
        pytest.param("pt_BR", "Você não tem nenhuma aposta com este ID.", marks=pytest.mark.pt_BR, id="pt_BR"),
    ]

    ticket_id_invalid: ClassVar[list] = [
        pytest.param(
            "en",
            'Type "ticket <ID>" with the numeric ID of the ticket.',
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            'Digite "ticket <ID>" com o número do ticket.',
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    ticket_open: ClassVar[list] = [
        pytest.param(
            "en",
            "The ticket of 5 cookies, created 0 seconds ago, with the numbers 1, 2, 3, "
            "no drawn numbers yet, the draw is 1.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "O ticket no valor de 5 cookies, criado há 0 segundo, com os números 1, 2, 3, "
            "ainda não teve números sorteados, o número do sorteio é 1.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    ticket_closed: ClassVar[list] = [
        pytest.param(
            "en",
            "The ticket of 5 cookies, closed 0 seconds ago, with the numbers 1, 2, 3, drawn 7, 8, 9, the draw was 1.",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "O ticket no valor de 5 cookies, encerrado há 0 segundo, com os números 1, 2, 3, "
            "números sorteados 7, 8, 9, o número do sorteio foi 1.",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]

    ticket_won: ClassVar[list] = [
        pytest.param(
            "en",
            "The ticket of 5 cookies, closed 0 seconds ago, with the numbers 1, 2, 3, "
            "drawn 7, 8, 9, the draw was 1 and you won 50 cookies!",
            marks=pytest.mark.en,
            id="en",
        ),
        pytest.param(
            "pt_BR",
            "O ticket no valor de 5 cookies, encerrado há 0 segundo, com os números 1, 2, 3, "
            "números sorteados 7, 8, 9, o número do sorteio foi 1 e você ganhou 50 cookies!",
            marks=pytest.mark.pt_BR,
            id="pt_BR",
        ),
    ]
