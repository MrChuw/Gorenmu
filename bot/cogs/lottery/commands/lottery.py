from __future__ import annotations

from typing import TYPE_CHECKING

from bot.cogs.lottery.data import tools
from bot.ext import Context, Response, commands
from bot.utils import Check

from .translations import Translations

if TYPE_CHECKING:
    from bot.bot import Gorenmu


class LotteryCmd(commands.CustomComponent):
    def __init__(self, bot: Gorenmu) -> None:
        self.bot = bot
        self.translations: Translations = Translations(bot=bot, parent=self)

    @commands.Component.guard()
    async def guards_component(self, ctx: Context) -> bool:
        return await Check.lottery_seed(ctx)

    @commands.group(name="lottery", aliases=["loterica", "loteria"], invoke_fallback=True)
    async def lottery(self, ctx: Context) -> Response:
        """Lottery hub: place bets, check your bets or look up a ticket by ID."""
        try:
            return self.translations.Lottery.invalid_option(ctx=ctx)
        except Exception as error:
            ctx.bot.log.warning(error, exc_info=error)
            await self.bot.CommandHandler.send_bug(ctx, error, ping=False)
            return self.translations.Exceptions.error()

    @lottery.command(name="bet")
    async def bet(self, ctx: Context, *, content: str = "") -> Response:
        """Places a bet: +lottery bet <numbers you want to bet>."""
        try:
            return await tools.bet_flow(ctx, self.translations, self.translations.Bet, content)
        except Exception as error:
            ctx.bot.log.warning(error, exc_info=error)
            await self.bot.CommandHandler.send_bug(ctx, error, ping=False)
            return self.translations.Exceptions.error()

    @lottery.command(name="check")
    async def check(self, ctx: Context, scope: str = "") -> Response:
        """Lists your bets: current by default, "old" for the past ones."""
        translations = self.translations.Check
        try:
            text = scope.lower().strip()
            lang = tools.user_lang(ctx)
            if text in translations.get_list_by_lang(lang, "past_words"):
                return await tools.consultation_history(ctx, translations, past=True)
            if text in translations.get_list_by_lang(lang, "current_words") or not text:
                return await tools.consultation_history(ctx, translations, past=False)
            return translations.invalid_scope(ctx=ctx)
        except Exception as error:
            ctx.bot.log.warning(error, exc_info=error)
            await self.bot.CommandHandler.send_bug(ctx, error, ping=False)
            return self.translations.Exceptions.error()

    @lottery.command(name="ticket")
    async def ticket(self, ctx: Context, ticket_id: str) -> Response:
        """Shows the details of one of your tickets: +lottery ticket <ID>."""
        translations = self.translations.Ticket
        try:
            id_number = int(ticket_id)
        except ValueError:
            return translations.ticket_id_invalid(ctx=ctx)
        try:
            return await tools.ticket(ctx, translations, id_number)
        except Exception as error:
            ctx.bot.log.warning(error, exc_info=error)
            await self.bot.CommandHandler.send_bug(ctx, error, ping=False)
            return self.translations.Exceptions.error()


async def setup(bot: Gorenmu) -> None:
    await bot.add_component(LotteryCmd(bot))
