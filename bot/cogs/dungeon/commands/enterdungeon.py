from __future__ import annotations

import contextlib
import datetime
from typing import TYPE_CHECKING

from bot.cogs.dungeon.dados import classe
from bot.ext import Context, Response, commands
from bot.models.user_extras.player import Player
from bot.utils import TimeTools

from .translations import Translations

if TYPE_CHECKING:
    from bot.bot import Gorenmu


class EnterDungeonCmd(commands.CustomComponent):
    def __init__(self, bot: Gorenmu) -> None:
        self.bot = bot
        self.translations: Translations = Translations(bot=bot, parent=self)
        self.TimeTools: TimeTools = TimeTools()

    async def component_before_invoke(self, ctx: Context) -> None:
        self.translations.ctx_set(ctx)

    @commands.command(name="enterdungeon", aliases=["ed"])
    async def enterdungeon(self, ctx: Context, *, content: str = "") -> Response:
        translations = self.translations.DungeonEnter
        lang = getattr(getattr(ctx, "user", None), "language", None) or "en"
        choice = content.lower()
        dt = (
            ctx.message.timestamp
            if ctx.message.timestamp
            else datetime.datetime.now(datetime.UTC) + datetime.timedelta(hours=-3)
        )
        await ctx.user.fetch_related("player")
        player = None
        with contextlib.suppress(IndexError):
            player = (await ctx.user.player)[0]
        class_input = choice.strip()
        class_words = class_input.split()
        if (
            not player
            and len(class_words) > 1
            and class_words[-1]
            in {
                "light",
                "dark",
                "luz",
                "trevas",
                "claro",
                "escuro",
            }
        ):
            class_input = " ".join(class_words[:-1])
        if player:
            player: Player
            if not player.sub_class and player.level >= 30:
                if sub_class := classe.choose_sub_class(choice, player.class_, player.gender, lang=lang):
                    player.sub_class = sub_class
                    await player.save()
                    class_choice = classe.create_classes(lang=lang)[player.class_][player.gender][player.sub_class][
                        player.level // 10
                    ]
                    return translations.class_rank_up(class_choice)
                else:
                    option1, option2 = classe.options_sub_class(player.class_, player.gender, lang=lang)
                    return translations.class_to_choose(option1, option2, success=False)
            elif player.dungeon:
                if choice and choice.split()[0] in ["1", "2"]:
                    player, response = classe.resume_dungeon(player, choice.split()[0], multiplier=1, lang=lang)
                    await player.save()
                    return translations.dungeon_result(response)
                else:
                    return translations.dungeon_result(classe.generate_dungeon(player.dungeon, lang=lang)[0]["quote"])
            elif cooldown := self.TimeTools.Others.on_cooldown(player.updated_at, now=dt, s=5000):
                cooldown_string = self.translations.SupportTools.TimeTools.Humanize().precisedelta(cooldown)
                return translations.cooldown(cooldown_string)
            else:
                d, player.dungeon = classe.generate_dungeon(lang=lang)
                await player.save()
                return translations.dungeon_result(d["quote"])
        elif class_choice := classe.choose_class(class_input, lang=lang):
            player: Player = await Player.create(
                user=ctx.user,
                id=ctx.user.id,
                class_=class_choice["class_"],
                gender=class_choice["gender"],
                dungeon=classe.generate_dungeon(lang=lang)[1],
            )
            emoji = classe.create_classes(lang=lang)[class_choice["class_"]]["emoji"]
            class_name = next(name for name, data in classe.options_class(lang=lang).items() if data == class_choice)
            return translations.class_choice(class_name, emoji)
        else:
            # adicionar que o player tem que dizer o "path" light or dark que seria a subclass
            available_classes = ", ".join(classe.options_class(lang=lang))
            return translations.class_first_choice(available_classes)


async def setup(bot: Gorenmu) -> None:
    await bot.add_component(EnterDungeonCmd(bot))


async def teardown(bot: Gorenmu) -> None: ...  # NOQA
