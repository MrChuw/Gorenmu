from __future__ import annotations

import contextlib
from typing import TYPE_CHECKING

from bot.cogs.dungeon.dados.classe import load_dungeonrank
from bot.ext import Context, Response, commands
from bot.models.user_extras.player import Player

from .translations import Translations

if TYPE_CHECKING:
    from bot.bot import Gorenmu


class DungeonRankCmd(commands.CustomComponent):
    def __init__(self, bot: Gorenmu) -> None:
        self.bot = bot
        self.translations: Translations = Translations(bot=bot, parent=self)

    @commands.command(name="dungeonrank", aliases=["drank"])
    async def dungeonrank(self, ctx: Context, *, arg: str = "") -> Response:
        translations = self.translations.DungeonRank
        lang = getattr(ctx.user, "language", None) or "en"
        dungeonrank_dict = load_dungeonrank(lang)
        rank_dict = dungeonrank_dict.get(arg, dungeonrank_dict["default"])
        order_by = rank_dict["order_by"]
        title = rank_dict["title"]
        class_ = rank_dict["class_"]
        players = (
            await Player.filter(class_=class_).order_by(f"-{order_by}", "-xp").prefetch_related("user")
            if class_
            else await Player.all().order_by(f"-{order_by}", "-xp").prefetch_related("user")
        )
        if arg == "winrate":
            for player in players:
                total = player.wins + player.defeats
                if total == 0 or total < 500:
                    player.wins = 0
                else:
                    player.wins = round(player.wins / (total or 1) * 100, 2)
            players = sorted(players, key=lambda x: x.wins, reverse=True)
        emojis = "🏆🥈🥉🏅🏅"
        top_10ish = [
            f"{emoji} @{player.user.name}: ({getattr(player, order_by)})"
            for emoji, player in zip(emojis, players, strict=False)
        ]
        tops = " ".join(top_10ish)
        await ctx.user.fetch_related("player")
        player_user = None
        with contextlib.suppress(IndexError):
            player_user = (await ctx.user.player)[0]
        if player_user:
            user_index = players.index(player_user) + 1 if player_user.class_ == class_ or class_ is None else 0
        else:
            user_index = 0
        if arg == "winrate":
            total = player_user.wins + player_user.defeats if player_user else 0
            winrate = 0 if total == 0 else round(player_user.wins / (total or 1) * 100, 2) if player_user else 0
            return translations.winrate(len(top_10ish), title, tops, user_index, winrate, title)
        if user_index != 0:
            su_title = title if title in ["wins", "defeats", "vitórias", "derrotas", "dungeons"] else "levels"
            resto = translations.player_rank(user_index, getattr(player_user, order_by) if player_user else 0, su_title)
        else:
            resto = ""
        return translations.normal(len(top_10ish), title, tops, resto)


async def setup(bot: Gorenmu) -> None:
    await bot.add_component(DungeonRankCmd(bot))


async def teardown(bot: Gorenmu) -> None: ...  # NOQA
