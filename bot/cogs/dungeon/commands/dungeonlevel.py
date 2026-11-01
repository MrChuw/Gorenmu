from __future__ import annotations

import contextlib
from typing import TYPE_CHECKING

from bot.cogs.dungeon.dados import classe
from bot.ext import Context, Response, commands
from bot.models.user import User

from .translations import Translations

if TYPE_CHECKING:
    from bot.bot import Gorenmu


class DungeonLevelCmd(commands.CustomComponent):
    def __init__(self, bot: Gorenmu) -> None:
        self.bot = bot
        self.translations: Translations = Translations(bot=bot, parent=self)

    @commands.command(name="dungeonlevel", aliases=["dlvl", "dlevel"])
    async def dungeonlevel(self, ctx: Context, *, name: str = "") -> Response:
        translations = self.translations.DungeonLevel
        lang = getattr(ctx.user, "language", None) or "en"
        name = name or ctx.author_display_name
        mention = self.translations.SupportTools.LanguageContext.mention(ctx.author_display_name, name)
        if name == ctx.author_display_name:
            user = ctx.user
        else:
            user = await User.get_user_or_none(ctx, self.translations, name)

        if name == self.bot.bot_user.name:
            return translations.bot_nick()
        if not user:
            return self.translations.Exceptions.user_not_found_name(name)

        await user.fetch_related("player")
        player = None
        with contextlib.suppress(IndexError):
            player = (await user.player)[0]
        if player:
            if not player.sub_class:
                return translations.no_class_chosen(mention)
            await self.bot.memcache.DungeonCache.set(user, user.player)  # ty: ignore[invalid-argument-type]
            total = player.wins + player.defeats
            winrate = player.wins / (total or 1) * 100
            classes = classe.create_classes(lang=lang)
            lvl = player.level // 10 if player.level < 60 else 6
            sub_class = classes[player.class_][player.gender][player.sub_class][lvl]
            return translations.player_status(
                mention, sub_class, player.level, player.xp, total, player.wins, player.defeats, winrate
            )
        elif not player and user == ctx.user:
            return translations.not_played(mention)
        else:
            return translations.player_not_found(mention)


async def setup(bot: Gorenmu) -> None:
    await bot.add_component(DungeonLevelCmd(bot))


async def teardown(bot: Gorenmu) -> None: ...  # NOQA
