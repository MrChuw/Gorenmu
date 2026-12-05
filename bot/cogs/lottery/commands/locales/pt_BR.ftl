# Translation for Lottery (ported from the old apostas cog)

# Lottery group command
Lottery-invalid_option = Opção desconhecida. As opções da lotérica são: "bet" (fazer uma aposta), "check" (consultar suas apostas) ou "ticket <ID>" (verificar um ticket específico).
Lottery-deco_helper = Usado para gerenciar suas apostas da lotérica.
Lottery-deco_usage = Para usar: {$prefix1}lottery <opção>
Lottery-deco_description = Este comando é o centro da lotérica: "bet" faz uma aposta, "check" lista suas apostas atuais ou antigas, e "ticket <ID>" mostra os detalhes de um ticket.

# Bet command
Bet-lottery_lock = Desculpe, a lotérica está fechada enquanto os resultados estão sendo computados.
Bet-only_numbers = Envie apenas números de 1 a 60.
Bet-duplicate_numbers = Por favor, escolha números não repetidos.
Bet-minimum_bet = Por favor, escolha no mínimo 3 números.
Bet-too_much_numbers = Você não pode apostar em mais de 15 números.
Bet-not_enough_cookies = Você não tem cookies suficientes para fazer uma aposta. A quantidade de cookies que vc precisa é {$value}
Bet-bet_place = A aposta foi criada com os números {$numbers} e o valor de {$value} cookies. (ID: {$id})

Bet-deco_helper = Usado para criar ou verificar apostas.
Bet-deco_usage = Para usar: {$prefix1}bet <números que você quer apostar>
Bet-deco_description = Este comando é usado para criar ou consultar apostas. Elas devem ser feitas utilizando números entre 1 e 60, com até 6 números por aposta, no valor de 5 cookies (apostas com mais de 6 números são permitidas, mas é mais caro, e vão até 15 números).
Bet-cmd_res = A aposta foi criada com os números 1 2 3 4 5 6 e o valor de 5 cookies. (ID: 1)

# Admonitions
Bet-adm_lottery_title = Lotérica
Bet-adm_lottery_msg = As apostas antigas continuam registradas e podem ser consultadas com o comando "lottery".

# Check command
Check-invalid_scope = Opção inválida. Use "old" (velhas/passadas) para consultar suas apostas passadas ou "current" (atuais/novas) para suas apostas ativas.
Check-old_bets = Suas apostas passadas são: {$ids}, com o valor total de {$value}.
Check-no_old_bets_found = Você não possui nenhuma aposta passada/fechada.
Check-active_bets = Suas apostas atuais são: {$ids}, com o valor total de {$value}.
Check-no_active_bets_found = Você não possui nenhuma aposta ativa na rodada atual.
Check-past_words = velhas, passadas
Check-current_words = atuais, novas

Check-deco_helper = Usado para listar suas apostas atuais ou antigas da lotérica.
Check-deco_usage = Para usar: {$prefix1}lottery check [old|current]
Check-deco_description = Este comando lista suas apostas da lotérica. Sem argumentos lista as apostas atuais; use "old" (velhas/passadas) para listar as antigas.
Check-cmd_res = Suas apostas atuais são: 1, 2, com o valor total de 10.

# Admonitions
Check-adm_check_title = Consultar
Check-adm_check_msg = Use "old" para ver suas apostas passadas (fechadas). Apostas em aberto contam para o sorteio atual.

# Ticket command
Ticket-no_bet_id = Você não tem nenhuma aposta com este ID.
Ticket-ticket_id_invalid = Digite "ticket <ID>" com o número do ticket.
Ticket-ticket_open = O ticket no valor de {$value} cookies, criado há {$created}, com os números {$numbers}, ainda não teve números sorteados, o número do sorteio é {$id}.
Ticket-ticket_closed = O ticket no valor de {$value} cookies, encerrado há {$closed}, com os números {$numbers}, números sorteados {$drawn}, o número do sorteio foi {$id}.
Ticket-ticket_won = O ticket no valor de {$value} cookies, encerrado há {$closed}, com os números {$numbers}, números sorteados {$drawn}, o número do sorteio foi {$id} e você ganhou {$earned} cookies!

Ticket-deco_helper = Usado para verificar os detalhes de um ticket da lotérica pelo ID.
Ticket-deco_usage = Para usar: {$prefix1}lottery ticket <ID>
Ticket-deco_description = Este comando mostra os detalhes de um dos seus tickets: o valor, os números, o sorteio e o resultado. Use "check" para encontrar os IDs dos tickets.
Ticket-cmd_res = O ticket no valor de 5 cookies, criado há 0 segundo, com os números 1, 2, 3, ainda não teve números sorteados, o número do sorteio é 1.

# Admonitions
Ticket-adm_ticket_title = Ticket
Ticket-adm_ticket_msg = O ID do ticket aparece na mensagem de confirmação da aposta; você também pode listar suas apostas com "check".

# Rotina do sorteio semanal (sem contexto de comando: o idioma vem do ganhador)
Routine-remind_message = Você ganhou {$gain} cookies na lotérica! Os tickets ganhadores foram: {$ids}
