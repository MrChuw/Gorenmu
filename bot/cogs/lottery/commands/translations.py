from __future__ import annotations

from typing import TYPE_CHECKING

from bot.ext import Admonitions, CommandExemples, Response, TBase, TranslationBase

if TYPE_CHECKING:
    from bot.bot import Gorenmu
    from bot.ext import Context

    from .bet import BetCmd
    from .lottery import LotteryCmd
    from .routine import LotteryRoutineCmd


class Translations(TranslationBase):
    def __init__(self, bot: Gorenmu, parent: BetCmd | LotteryCmd | LotteryRoutineCmd) -> None:
        super().__init__(bot=bot, file=__file__, upper=parent)
        self.Lottery: Lottery = Lottery(self)
        self.Bet: Bet = Bet(self)
        self.Check: Check = Check(self)
        self.Ticket: Ticket = Ticket(self)
        self.Routine: Routine = Routine(self)


class Lottery(TBase):
    def __init__(self, parent: Translations):
        self.prefix = "Lottery"
        super().__init__(parent, __file__)

    # region Responses.

    def invalid_option(self, ctx: Context | None = None) -> Response:
        text = self.get_text(self._cname)
        return Response(ctx=ctx or self.ctx_get(), success=False, response=text)

    # endregion

    # region Decorators.

    def deco_helper(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)

    def deco_usage(self, prefix: str | None = None, *args, **kwargs) -> str:
        return self.get_text(self._cname, prefix1=prefix)

    def deco_description(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)

    # endregion


class Bet(TBase):
    def __init__(self, parent: Translations):
        self.prefix = "Bet"
        super().__init__(parent, __file__)

    # region Responses.

    def lottery_lock(self, ctx: Context | None = None) -> Response:
        text = self.get_text(self._cname)
        return Response(ctx=ctx or self.ctx_get(), success=False, response=text)

    def only_numbers(self, ctx: Context | None = None) -> Response:
        text = self.get_text(self._cname)
        return Response(ctx=ctx or self.ctx_get(), success=False, response=text)

    def duplicate_numbers(self, ctx: Context | None = None) -> Response:
        text = self.get_text(self._cname)
        return Response(ctx=ctx or self.ctx_get(), success=False, response=text)

    def minimum_bet(self, ctx: Context | None = None) -> Response:
        text = self.get_text(self._cname)
        return Response(ctx=ctx or self.ctx_get(), success=False, response=text)

    def too_much_numbers(self, ctx: Context | None = None) -> Response:
        text = self.get_text(self._cname)
        return Response(ctx=ctx or self.ctx_get(), success=False, response=text)

    def not_enough_cookies(self, value: int, ctx: Context | None = None) -> Response:
        text = self.get_text(self._cname, value=value)
        return Response(ctx=ctx or self.ctx_get(), success=False, response=text)

    def bet_place(self, numbers: str, value: int, ticket: int, ctx: Context | None = None) -> Response:
        text = self.get_text(self._cname, numbers=numbers, value=value, id=ticket)
        return Response(ctx=ctx or self.ctx_get(), success=True, response=text)

    # endregion

    # region Decorators.

    def deco_helper(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)

    def deco_usage(self, prefix: str | None = None, *args, **kwargs) -> str:
        return self.get_text(self._cname, prefix1=prefix, prefix2=prefix)

    def deco_description(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)

    def deco_commands(self, *args, **kwargs) -> CommandExemples:
        return CommandExemples([{"args": "1 2 3 4 5 6", "response": self.get_text("cmd_res")}])

    def deco_admonitions(self, *args, **kwargs) -> Admonitions:
        return Admonitions(
            [
                {
                    "admonition_type": "info",
                    "position": "bottom",
                    "title": self.get_text("adm_lottery_title"),
                    "message": self.get_text("adm_lottery_msg"),
                },
            ]
        )

    # endregion


class Check(TBase):
    def __init__(self, parent: Translations):
        self.prefix = "Check"
        super().__init__(parent, __file__)

    # region Responses.

    def invalid_scope(self, ctx: Context | None = None) -> Response:
        text = self.get_text(self._cname)
        return Response(ctx=ctx or self.ctx_get(), success=False, response=text)

    def old_bets(self, ids: str, value: int, ctx: Context | None = None) -> Response:
        text = self.get_text(self._cname, ids=ids, value=value)
        return Response(ctx=ctx or self.ctx_get(), success=True, response=text)

    def no_old_bets_found(self, ctx: Context | None = None) -> Response:
        text = self.get_text(self._cname)
        return Response(ctx=ctx or self.ctx_get(), success=False, response=text)

    def active_bets(self, ids: str, value: int, ctx: Context | None = None) -> Response:
        text = self.get_text(self._cname, ids=ids, value=value)
        return Response(ctx=ctx or self.ctx_get(), success=True, response=text)

    def no_active_bets_found(self, ctx: Context | None = None) -> Response:
        text = self.get_text(self._cname)
        return Response(ctx=ctx or self.ctx_get(), success=False, response=text)

    # endregion

    # region Decorators.

    def deco_helper(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)

    def deco_usage(self, prefix: str | None = None, *args, **kwargs) -> str:
        return self.get_text(self._cname, prefix1=prefix)

    def deco_description(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)

    def deco_commands(self, *args, **kwargs) -> CommandExemples:
        return CommandExemples([{"args": "", "response": self.get_text("cmd_res")}])

    def deco_admonitions(self, *args, **kwargs) -> Admonitions:
        return Admonitions(
            [
                {
                    "admonition_type": "info",
                    "position": "bottom",
                    "title": self.get_text("adm_check_title"),
                    "message": self.get_text("adm_check_msg"),
                },
            ]
        )

    # endregion


class Ticket(TBase):
    def __init__(self, parent: Translations):
        self.prefix = "Ticket"
        super().__init__(parent, __file__)

    # region Responses.

    def no_bet_id(self, ctx: Context | None = None) -> Response:
        text = self.get_text(self._cname)
        return Response(ctx=ctx or self.ctx_get(), success=False, response=text)

    def ticket_id_invalid(self, ctx: Context | None = None) -> Response:
        text = self.get_text(self._cname)
        return Response(ctx=ctx or self.ctx_get(), success=False, response=text)

    def ticket_open(self, value: int, created: str, numbers: str, id: int, ctx: Context | None = None) -> Response:  # NOQA: A002
        text = self.get_text(self._cname, value=value, created=created, numbers=numbers, id=id)
        return Response(ctx=ctx or self.ctx_get(), success=True, response=text)

    def ticket_closed(
        self, value: int, closed: str, numbers: str, drawn: str, id: int, ctx: Context | None = None
    ) -> Response:  # NOQA: A002
        text = self.get_text(self._cname, value=value, closed=closed, numbers=numbers, drawn=drawn, id=id)
        return Response(ctx=ctx or self.ctx_get(), success=True, response=text)

    def ticket_won(
        self, value: int, closed: str, numbers: str, drawn: str, id: int, earned: int, ctx: Context | None = None
    ) -> Response:  # NOQA: A002
        text = self.get_text(
            self._cname, value=value, closed=closed, numbers=numbers, drawn=drawn, id=id, earned=earned
        )
        return Response(ctx=ctx or self.ctx_get(), success=True, response=text)

    # endregion

    # region Decorators.

    def deco_helper(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)

    def deco_usage(self, prefix: str | None = None, *args, **kwargs) -> str:
        return self.get_text(self._cname, prefix1=prefix)

    def deco_description(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)

    def deco_commands(self, *args, **kwargs) -> CommandExemples:
        return CommandExemples([{"args": "1", "response": self.get_text("cmd_res")}])

    def deco_admonitions(self, *args, **kwargs) -> Admonitions:
        return Admonitions(
            [
                {
                    "admonition_type": "info",
                    "position": "bottom",
                    "title": self.get_text("adm_ticket_title"),
                    "message": self.get_text("adm_ticket_msg"),
                },
            ]
        )

    # endregion


class Routine(TBase):
    """Winner reminder, built in the winner's language without a command context."""

    def __init__(self, parent: Translations):
        self.prefix = "Routine"
        super().__init__(parent, __file__)

    # region Routine messages.

    def remind_message(self, gain: int, ids: str, lang: str) -> str:
        return self.get_text_by_lang(lang, self._cname, gain=gain, ids=ids)

    # endregion
