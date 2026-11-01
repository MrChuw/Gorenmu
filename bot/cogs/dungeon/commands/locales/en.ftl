# DungeonLevel
DungeonLevel-player_status = { $mention }: { $sub_class } | Level { $level } | XP { $xp } | Total { $total } | Wins { $wins } | Defeats { $defeats } | Winrate { $winrate }%
DungeonLevel-bot_nick = I cannot check the bot's level.
DungeonLevel-no_class_chosen = { $mention } hasn't chosen a subclass yet.
DungeonLevel-not_played = { $mention } hasn't played yet.
DungeonLevel-player_not_found = Player { $mention } not found.
DungeonLevel-deco_helper = Check dungeon level and stats.
DungeonLevel-deco_usage = Usage: { $prefix }dungeonlevel <name>
DungeonLevel-deco_description = Shows level, XP, wins, defeats and winrate.

# DungeonRank
DungeonRank-normal = Top { $count }: { $title } | { $tops } { $resto }
DungeonRank-winrate = Winrate { $title }: { $tops } | Your rank: { $user_index } | Winrate: { $winrate }% { $title2 }
DungeonRank-player_rank = You are in { $user_index }th place with { $value } { $su_title }
DungeonRank-deco_helper = Check dungeon ranking.
DungeonRank-deco_usage = Usage: { $prefix }dungeonrank <type>
DungeonRank-deco_description = Shows top players.

# DungeonEnter
DungeonEnter-class_rank_up = You ranked up! Now you are { $class_choice }
DungeonEnter-class_to_choose = Choose a subclass: { $option1 } or { $option2 }
DungeonEnter-dungeon_result = { $response }
DungeonEnter-class_choice = You chose { $choice }! { $emoji }
DungeonEnter-class_first_choice = Choose an initial class: { $classes }. Choose your light or dark path at level 30.
DungeonEnter-cooldown = Wait { $cooldown_string } before entering again.
DungeonEnter-deco_helper = Enter the dungeon, make your choice and gain experience.
DungeonEnter-deco_usage = Usage: { $prefix }enterdungeon <choice>
DungeonEnter-deco_description = Command to enter the dungeon.

# DungeonFast
DungeonFast-class_to_choose = { $prefix } You need to choose a subclass: { $option1 } or { $option2 }
DungeonFast-dungeon_result = { $response }
DungeonFast-cooldown = Wait { $cooldown_string } before entering again.
DungeonFast-class_first_choice = { $prefix } You need to choose a class first.
DungeonFast-deco_helper = Fast dungeon entry.
DungeonFast-deco_usage = Usage: { $prefix }fastdungeon
DungeonFast-deco_description = Enter dungeon without subclass choice.
