# Translation for Marry
Marry-deco_helper = Marry command help.
Marry-deco_usage = Usage: { $prefix }marry <name>
Marry-deco_description = Propose marriage to another user using cookies.

# Commands
Marry-cmd_ex1_prefix = Example: marry Alice
Marry-cmd_ex1_res = Proposal sent!

Marry-cmd_ex2_prefix = Example: marry @specific_user
Marry-cmd_ex2_res = Proposal sent to specific user.

Marry-cmd_ex3_prefix = Example: marry [user], [alias]
Marry-cmd_ex3_res = Proposal sent using user or alias.

# Admonitions
Marry-adm_title = Note
Marry-adm_msg = Marriage requires 50 cookies.

Marry-bot = You can't marry the bot.
Marry-yourself = You can't marry yourself.
Marry-user_not_found = User { $name } not found.
Marry-proposal_already_in_progress = A proposal is already in progress with { $someone }.
Marry-someone_arrived_first = { $someone } arrived first for { $name }.
Marry-author_limit_reached = You have reached the maximum number of weddings ({ $max_weddings }).
Marry-already_married = You are already married to { $max_weddings }.
Marry-limit_reached = { $name } has reached the maximum number of weddings ({ $max_weddings }).
Marry-not_enough_cookies = Not enough cookies. You need { $amount } more.
Marry-not_enough_cookies2 = Not enough cookies for { $name }.
Marry-proposal_message = You have proposed to { $name }. They have 180 seconds to respond with yes/no.
Marry-timeout = The proposal timed out.
Marry-proposal_accept = { $pedido_name } accepted the proposal from { $name }!
Marry-proposal_denied = { $message_chatter_name } denied the proposal from { $name }.
Marry-no_proposal = No proposal found.

# MarryAge
MarryAge-deco_helper = Shows a user's marriage history.
MarryAge-deco_usage = Usage: { $prefix }marryage <name> [marriages/divorces]
MarryAge-deco_description = Shows who a user married and when, plus the divorces.
MarryAge-bot = You can't check the bot's marriages.
MarryAge-user_not_found = User { $name } not found.
MarryAge-not_married = @{ $name } never married or has no active marriage.
MarryAge-married = @{ $name } married @{ $partner } { $timeago } ago.
MarryAge-divorced = @{ $name } divorced @{ $partner } { $timeago } ago. Divorce requested by @{ $partner2 }.
MarryAge-response = { $weddings }
MarryAge-no_divorces = @{ $name } has no divorces.
MarryAge-invalid_option = Invalid option "{ $opcao }". Use "marriages" or "divorces".

# Divorce
Divorce-bot = You can't divorce the bot.
Divorce-yourself = You can't divorce yourself.
Divorce-user_not_found = User @{ $name } not found.
Divorce-not_married = You are not married.
Divorce-wrong_person = You are not married to @{ $name }.
Divorce-divorce = You divorced @{ $name }.
Divorce-deco_usage = Usage: +divorce <name>
Divorce-deco_helper = Divorce command help.
Divorce-deco_description = Divorce a user.
