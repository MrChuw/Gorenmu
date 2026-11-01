from __future__ import annotations

import contextlib
import datetime
from typing import TYPE_CHECKING

from bot.cogs.dungeon.dados.classe import options_sub_class, resume_dungeon
from bot.ext import Context, Response, commands
from bot.models.user_extras.player import Player
from bot.utils import TimeTools

from .translations import Translations

if TYPE_CHECKING:
    from bot.bot import Gorenmu


class DungeonFastCmd(commands.CustomComponent):
    def __init__(self, bot: Gorenmu) -> None:
        self.bot = bot
        self.translations: Translations = Translations(bot=bot, parent=self)
        self.TimeTools: TimeTools = TimeTools()

    @commands.command(name="fastdungeon", aliases=["fed", "fd"])
    async def fastdungeon(self, ctx: Context, *, content: str = "") -> Response:
        translations = self.translations.DungeonFast
        lang = getattr(getattr(ctx, "user", None), "language", None) or "en"
        player = None
        await ctx.user.fetch_related("player")
        with contextlib.suppress(IndexError):
            player: Player = (await ctx.user.player)[0]
        if player:
            dt = (
                ctx.message.timestamp
                if ctx.message.timestamp
                else datetime.datetime.now(datetime.UTC) + datetime.timedelta(hours=-3)
            )
            if not player.sub_class and player.level >= 30:
                option1, option2 = options_sub_class(player.class_, player.gender, lang=lang)
                return translations.class_to_choose(ctx.prefix, option1, option2)
            elif cooldown := self.TimeTools.Others.on_cooldown(player.updated_at, now=dt, s=600):
                cooldown_string = self.translations.SupportTools.TimeTools.Humanize().precisedelta(cooldown)
                return translations.cooldown(cooldown_string)
            else:
                player, response = resume_dungeon(player, multiplier=1, lang=lang)
                player.last_at = ctx.message.timestamp
                await player.save()
                return translations.dungeon_result(response)
        else:
            return translations.class_first_choice(ctx.prefix)


async def setup(bot: Gorenmu) -> None:
    await bot.add_component(DungeonFastCmd(bot))


async def teardown(bot: Gorenmu) -> None: ...  # NOQA
