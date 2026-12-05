# Translation for Lottery (ported from the old apostas cog)

# Lottery group command
Lottery-invalid_option = Unknown option. The lottery options are: "bet" (place a bet), "check" (consult your bets) or "ticket <ID>" (check a specific ticket).
Lottery-deco_helper = Used to manage your lottery bets.
Lottery-deco_usage = To use: {$prefix1}lottery <option>
Lottery-deco_description = This command is the lottery hub: "bet" places a bet, "check" lists your current or past bets, and "ticket <ID>" shows the details of one ticket.

# Bet command
Bet-lottery_lock = Sorry, the lottery is closed while the results are being computed.
Bet-only_numbers = Only send numbers from 1 to 60.
Bet-duplicate_numbers = Please choose non-duplicate numbers.
Bet-minimum_bet = Please choose at least 3 numbers.
Bet-too_much_numbers = You cannot bet on more than 15 numbers.
Bet-not_enough_cookies = You don't have enough cookies to place a bet. The number of cookies you need is {$value}
Bet-bet_place = The bet has been placed with the numbers {$numbers} and a value of {$value} cookies. (ID: {$id})

Bet-deco_helper = Used to create or check bets.
Bet-deco_usage = To use: {$prefix1}bet <numbers you want to bet>
Bet-deco_description = This command is used to create or check bets. Bets must be made using numbers between 1 and 60, with up to 6 numbers per bet, at the cost of 5 cookies (bets with more than 6 numbers are allowed, but are more expensive, and go up to 15 numbers).
Bet-cmd_res = The bet has been placed with the numbers 1 2 3 4 5 6 and a value of 5 cookies. (ID: 1)

# Admonitions
Bet-adm_lottery_title = Lottery
Bet-adm_lottery_msg = Old bets stay registered and can be checked with the "lottery" command.

# Check command
Check-invalid_scope = Invalid option. Use "old" to consult your past bets or "current" for your active bets.
Check-old_bets = Your past bets are: {$ids}, with a total value of {$value}.
Check-no_old_bets_found = You don't have any past/closed bets.
Check-active_bets = Your current bets are: {$ids}, with a total value of {$value}.
Check-no_active_bets_found = You don't have any active bets in the current round.
Check-past_words = old
Check-current_words = current, present

Check-deco_helper = Used to list your current or past lottery bets.
Check-deco_usage = To use: {$prefix1}lottery check [old|current]
Check-deco_description = This command lists your lottery bets. Without arguments it lists your current bets; use "old" to list your past bets.
Check-cmd_res = Your current bets are: 1, 2, with a total value of 10.

# Admonitions
Check-adm_check_title = Check
Check-adm_check_msg = Use "old" to see your past (closed) bets. Open bets count towards the current draw.

# Ticket command
Ticket-no_bet_id = You don't have any bet with this ID.
Ticket-ticket_id_invalid = Type "ticket <ID>" with the numeric ID of the ticket.
Ticket-ticket_open = The ticket of {$value} cookies, created {$created} ago, with the numbers {$numbers}, no drawn numbers yet, the draw is {$id}.
Ticket-ticket_closed = The ticket of {$value} cookies, closed {$closed} ago, with the numbers {$numbers}, drawn {$drawn}, the draw was {$id}.
Ticket-ticket_won = The ticket of {$value} cookies, closed {$closed} ago, with the numbers {$numbers}, drawn {$drawn}, the draw was {$id} and you won {$earned} cookies!

Ticket-deco_helper = Used to check the details of one lottery ticket by its ID.
Ticket-deco_usage = To use: {$prefix1}lottery ticket <ID>
Ticket-deco_description = This command shows the details of one of your tickets: its value, numbers, draw and result. Use "check" to find the ticket IDs.
Ticket-cmd_res = The ticket of 5 cookies, created 0 seconds ago, with the numbers 1, 2, 3, no drawn numbers yet, the draw is 1.

# Admonitions
Ticket-adm_ticket_title = Ticket
Ticket-adm_ticket_msg = The ticket ID appears in the bet confirmation message; you can also list your bets with "check".

# Weekly draw routine (no command context: the language comes from the winner)
Routine-remind_message = You won {$gain} cookies in the lottery! The winning tickets were: {$ids}
