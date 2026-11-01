from bot.models.user import User
from bot.models.user_extras.player import Player


async def create_player(
    user: User,
    class_: str = "w",
    gender: str = "M",
    sub_class: str = "B",
    dungeon: int | None = None,
    wins: int = 0,
    defeats: int = 0,
    level: int = 1,
    xp: int = 0,
) -> Player:
    return await Player.create(
        id=user.id,
        user=user,
        class_=class_,
        gender=gender,
        sub_class=sub_class,
        dungeon=dungeon,
        wins=wins,
        defeats=defeats,
        level=level,
        xp=xp,
    )
