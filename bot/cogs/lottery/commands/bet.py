from __future__ import annotations

from typing import TYPE_CHECKING

from bot.cogs.lottery.data import tools
from bot.ext import Context, Response, commands
from bot.utils import Check

from .translations import Translations

if TYPE_CHECKING:
    from bot.bot import Gorenmu


class BetCmd(commands.CustomComponent):
    def __init__(self, bot: Gorenmu) -> None:
        self.bot = bot
        self.translations: Translations = Translations(bot=bot, parent=self)

    @commands.Component.guard()
    async def guards_component(self, ctx: Context) -> bool:
        return await Check.lottery_seed(ctx)

    @commands.command(name="bet", aliases=["aposta"])
    async def bet(self, ctx: Context, *, content: str = "") -> Response:
        """Places a direct bet: +bet <numbers you want to bet>."""
        try:
            return await tools.bet_flow(ctx, self.translations, self.translations.Bet, content)
        except Exception as error:
            ctx.bot.log.warning(error, exc_info=error)
            await self.bot.CommandHandler.send_bug(ctx, error, ping=False)
            return self.translations.Exceptions.error()


async def setup(bot: Gorenmu) -> None:
    await bot.add_component(BetCmd(bot))
