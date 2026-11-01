from __future__ import annotations

from typing import TYPE_CHECKING

from bot.ext import Admonitions, CommandExemples, Response, TBase, TranslationBase

if TYPE_CHECKING:
    from bot.bot import Gorenmu

    from .marry import MarryCmd


class Translations(TranslationBase):
    def __init__(self, bot: Gorenmu, parent: MarryCmd) -> None:
        super().__init__(bot=bot, file=__file__, upper=parent)
        self.parent: MarryCmd
        self.Marry: Marry = Marry(parent=self)
        self.MarryAge: MarryAge = MarryAge(parent=self)
        self.Divorce: Divorce = Divorce(parent=self)


class Marry(TBase):
    def __init__(self, parent: Translations):
        self.prefix = "Marry"
        super().__init__(parent, __file__)

    def bot(self, **kwargs) -> Response:
        text = self.get_text(self._cname, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def yourself(self, **kwargs) -> Response:
        text = self.get_text(self._cname, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def user_not_found(self, name, **kwargs) -> Response:
        text = self.get_text(self._cname, name=name, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def proposal_already_in_progress(self, someone, **kwargs) -> Response:
        text = self.get_text(self._cname, someone=someone, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def someone_arrived_first(self, someone, name, **kwargs) -> Response:
        text = self.get_text(self._cname, someone=someone, name=name, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def author_limit_reached(self, max_weddings, **kwargs) -> Response:
        text = self.get_text(self._cname, max_weddings=max_weddings, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def already_married(self, max_weddings, **kwargs) -> Response:
        text = self.get_text(self._cname, max_weddings=max_weddings, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def limit_reached(self, name, max_weddings, **kwargs) -> Response:
        text = self.get_text(self._cname, name=name, max_weddings=max_weddings, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def not_enough_cookies(self, amount, **kwargs) -> Response:
        text = self.get_text(self._cname, amount=amount, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def proposal_message(self, **kwargs) -> str:
        return self.get_text(self._cname, **kwargs)

    def timeout(self, **kwargs) -> Response:
        text = self.get_text(self._cname, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def proposal_accept(self, pedido_name, name, **kwargs) -> Response:
        text = self.get_text(self._cname, pedido_name=pedido_name, name=name, **kwargs)
        return Response(ctx=self.ctx_get(), success=True, response=text)

    def proposal_denied(self, message_chatter_name, name, **kwargs) -> Response:
        text = self.get_text(self._cname, message_chatter_name=message_chatter_name, name=name, **kwargs)
        return Response(ctx=self.ctx_get(), success=True, response=text)

    def no_proposal(self, **kwargs) -> Response:
        text = self.get_text(self._cname, **kwargs)
        return Response(ctx=self.ctx_get(), success=True, response=text)

    def not_enough_cookies2(self, name, **kwargs) -> Response:
        text = self.get_text(self._cname, name=name, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    # --- Help Methods ---

    def deco_helper(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)

    def deco_usage(self, prefix: str | None = None, *args, **kwargs) -> str:
        return self.get_text(self._cname, prefix=prefix)

    def deco_description(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)

    def deco_commands(self, *args, **kwargs) -> CommandExemples:
        return CommandExemples(
            [
                {
                    "prefix": self.get_text("cmd_ex1_prefix"),
                    "args": "exemplo_arg",
                    "response": self.get_text("cmd_ex1_res"),
                },
                {
                    "prefix": self.get_text("cmd_ex2_prefix"),
                    "args": "nome_do_usuário",
                    "response": self.get_text("cmd_ex2_res"),
                },
                {
                    "prefix": self.get_text("cmd_ex3_prefix"),
                    "args": "[user], [alias]",
                    "response": self.get_text("cmd_ex3_res"),
                },
            ]
        )

    def deco_admonitions(self, *args, **kwargs) -> Admonitions:
        return Admonitions(
            [
                {
                    "admonition_type": "info",
                    "position": "top",
                    "title": self.get_text("adm_title"),
                    "message": self.get_text("adm_msg"),
                }
            ]
        )


class MarryAge(TBase):
    def __init__(self, parent: Translations):
        self.prefix = "MarryAge"
        super().__init__(parent, __file__)

    def mention(self, ctx, user, name, **kwargs) -> str:
        return name

    def bot(self, **kwargs) -> Response:
        text = self.get_text(self._cname, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def user_not_found(self, name, **kwargs) -> Response:
        text = self.get_text(self._cname, name=name, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def not_married(self, name, **kwargs) -> Response:
        text = self.get_text(self._cname, name=name, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def married(self, name, partner, timeago, **kwargs) -> str:
        return self.get_text(self._cname, name=name, partner=partner, timeago=timeago, **kwargs)

    def divorced(self, name, partner, timeago, partner2, **kwargs) -> str:
        return self.get_text(self._cname, name=name, partner=partner, timeago=timeago, partner2=partner2, **kwargs)

    def response(self, weddings, **kwargs) -> Response:
        text = self.get_text(self._cname, weddings=weddings, **kwargs)
        return Response(ctx=self.ctx_get(), success=True, response=text)

    def no_divorces(self, name, **kwargs) -> Response:
        text = self.get_text(self._cname, name=name, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def invalid_option(self, opcao, **kwargs) -> Response:
        text = self.get_text(self._cname, opcao=opcao, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def deco_helper(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)

    def deco_usage(self, prefix: str | None = None, *args, **kwargs) -> str:
        return self.get_text(self._cname, prefix=prefix)

    def deco_description(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)

    def deco_commands(self, *args, **kwargs) -> CommandExemples:
        return CommandExemples([])

    def deco_admonitions(self, *args, **kwargs) -> Admonitions:
        return Admonitions([])


class Divorce(TBase):
    def __init__(self, parent: Translations):
        self.prefix = "Divorce"
        super().__init__(parent, __file__)

    def bot(self, **kwargs) -> Response:
        text = self.get_text(self._cname, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def yourself(self, **kwargs) -> Response:
        text = self.get_text(self._cname, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def user_not_found(self, name, **kwargs) -> Response:
        text = self.get_text(self._cname, name=name, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def not_married(self, **kwargs) -> Response:
        text = self.get_text(self._cname, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def wrong_person(self, **kwargs) -> Response:
        text = self.get_text(self._cname, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def divorce(self, name, **kwargs) -> Response:
        text = self.get_text(self._cname, name=name, **kwargs)
        return Response(ctx=self.ctx_get(), success=True, response=text)

    def married(self, name, partner, timeago, **kwargs) -> str:
        return self.get_text(self._cname, name=name, partner=partner, timeago=timeago, **kwargs)

    def divorced(self, name, partner, timeago, partner2, **kwargs) -> str:
        return self.get_text(self._cname, name=name, partner=partner, timeago=timeago, partner2=partner2, **kwargs)

    def response(self, weddings, **kwargs) -> Response:
        text = self.get_text(self._cname, weddings=weddings, **kwargs)
        return Response(ctx=self.ctx_get(), success=True, response=text)

    def no_divorces(self, name, **kwargs) -> Response:
        text = self.get_text(self._cname, name=name, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def invalid_option(self, opcao, **kwargs) -> Response:
        text = self.get_text(self._cname, opcao=opcao, **kwargs)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def deco_helper(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)

    def deco_usage(self, prefix: str | None = None, *args, **kwargs) -> str:
        return self.get_text(self._cname, prefix=prefix)

    def deco_description(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)

    def deco_commands(self, *args, **kwargs) -> CommandExemples:
        return CommandExemples([])

    def deco_admonitions(self, *args, **kwargs) -> Admonitions:
        return Admonitions([])
