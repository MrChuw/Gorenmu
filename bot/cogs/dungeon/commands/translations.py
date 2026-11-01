from __future__ import annotations

from typing import TYPE_CHECKING

from bot.ext import Response, TBase, TranslationBase

if TYPE_CHECKING:
    from bot.bot import Gorenmu

    from .dungeonlevel import DungeonLevelCmd
    from .dungeonrank import DungeonRankCmd
    from .enterdungeon import EnterDungeonCmd
    from .fastdungeon import DungeonFastCmd


class Translations(TranslationBase):
    def __init__(
        self, bot: Gorenmu, parent: DungeonLevelCmd | DungeonRankCmd | EnterDungeonCmd | DungeonFastCmd
    ) -> None:
        super().__init__(bot=bot, file=__file__, upper=parent)
        self.parent: DungeonLevelCmd | DungeonRankCmd | EnterDungeonCmd | DungeonFastCmd
        self.DungeonLevel: DungeonLevel = DungeonLevel(parent=self)
        self.DungeonRank: DungeonRank = DungeonRank(parent=self)
        self.DungeonEnter: DungeonEnter = DungeonEnter(parent=self)
        self.DungeonFast: DungeonFast = DungeonFast(parent=self)


class DungeonLevel(TBase):
    def __init__(self, parent: Translations):
        self.prefix = "DungeonLevel"
        super().__init__(parent, __file__)

    def player_status(
        self, mention: str, sub_class: str, level: int, xp: int, total: int, wins: int, defeats: int, winrate: float
    ) -> Response:
        text = self.get_text(
            self._cname,
            mention=mention,
            sub_class=sub_class,
            level=level,
            xp=xp,
            total=total,
            wins=wins,
            defeats=defeats,
            winrate=f"{winrate:.2f}",
        )
        return Response(ctx=self.ctx_get(), success=True, response=text)

    def bot_nick(self) -> Response:
        text = self.get_text(self._cname)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def no_class_chosen(self, mention: str) -> Response:
        text = self.get_text(self._cname, mention=mention)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def player_not_found(self, mention: str) -> Response:
        text = self.get_text(self._cname, mention=mention)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def not_played(self, mention: str) -> Response:
        text = self.get_text(self._cname, mention=mention)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def deco_helper(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)

    def deco_usage(self, prefix: str | None = None, *args, **kwargs) -> str:
        return self.get_text(self._cname, prefix=prefix)

    def deco_description(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)


class DungeonRank(TBase):
    def __init__(self, parent: Translations):
        self.prefix = "DungeonRank"
        super().__init__(parent, __file__)

    def normal(self, count: int, title: str, tops: str, resto: str) -> Response:
        text = self.get_text(self._cname, count=count, title=title, tops=tops, resto=resto)
        return Response(ctx=self.ctx_get(), success=True, response=text)

    def winrate(self, count: int, title: str, tops: str, user_index: int, winrate: float, title2: str) -> Response:
        text = self.get_text(
            self._cname,
            count=count,
            title=title,
            tops=tops,
            user_index=user_index,
            winrate=f"{winrate:.2f}",
            title2=title2,
        )
        return Response(ctx=self.ctx_get(), success=True, response=text)

    def player_rank(self, user_index: int, value, su_title: str) -> str:
        return self.get_text(self._cname, user_index=user_index, value=value, su_title=su_title)

    def deco_helper(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)

    def deco_usage(self, prefix: str | None = None, *args, **kwargs) -> str:
        return self.get_text(self._cname, prefix=prefix)

    def deco_description(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)


class DungeonEnter(TBase):
    def __init__(self, parent: Translations):
        self.prefix = "DungeonEnter"
        super().__init__(parent, __file__)

    def class_rank_up(self, class_choice: str) -> Response:
        text = self.get_text(self._cname, class_choice=class_choice)
        return Response(ctx=self.ctx_get(), success=True, response=text)

    def class_to_choose(self, option1: str, option2: str, success: bool = True) -> Response:
        text = self.get_text(self._cname, option1=option1, option2=option2)
        return Response(ctx=self.ctx_get(), success=success, response=text)

    def dungeon_result(self, response: str) -> Response:
        text = self.get_text(self._cname, response=response)
        return Response(ctx=self.ctx_get(), success=True, response=text)

    def cooldown(self, cooldown_string: str) -> Response:
        text = self.get_text(self._cname, cooldown_string=cooldown_string)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def class_choice(self, choice: str, emoji: str) -> Response:
        text = self.get_text(self._cname, choice=choice, emoji=emoji)
        return Response(ctx=self.ctx_get(), success=True, response=text)

    def class_first_choice(self, classes: str) -> Response:
        text = self.get_text(self._cname, classes=classes)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def deco_helper(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)

    def deco_usage(self, prefix: str | None = None, *args, **kwargs) -> str:
        return self.get_text(self._cname, prefix=prefix)

    def deco_description(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)


class DungeonFast(TBase):
    def __init__(self, parent: Translations):
        self.prefix = "DungeonFast"
        super().__init__(parent, __file__)

    def class_to_choose(self, prefix: str, option1: str, option2: str, success: bool = False) -> Response:
        text = self.get_text(self._cname, prefix=prefix, option1=option1, option2=option2)
        return Response(ctx=self.ctx_get(), success=success, response=text)

    def dungeon_result(self, response: str) -> Response:
        text = self.get_text(self._cname, response=response)
        return Response(ctx=self.ctx_get(), success=True, response=text)

    def cooldown(self, cooldown_string: str) -> Response:
        text = self.get_text(self._cname, cooldown_string=cooldown_string)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def class_first_choice(self, prefix: str) -> Response:
        text = self.get_text(self._cname, prefix=prefix)
        return Response(ctx=self.ctx_get(), success=False, response=text)

    def deco_helper(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)

    def deco_usage(self, prefix: str | None = None, *args, **kwargs) -> str:
        return self.get_text(self._cname, prefix=prefix)

    def deco_description(self, *args, **kwargs) -> str:
        return self.get_text(self._cname)
