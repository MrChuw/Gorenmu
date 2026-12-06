from __future__ import annotations

import contextlib
import importlib.util
import inspect
import os
import sys
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import TYPE_CHECKING, Any

from bot.ext import Context, Response, commands
from bot.models import Cookies
from bot.utils import Role, SessionsCaches, StringTools
from bot.utils.ratelimiter import RateLimiter
from bot.utils.singleton import Singleton

from .translations import Translations

if TYPE_CHECKING:
    from bot.bot import Gorenmu


class AdminSmallCmds(commands.CustomComponent):
    def __init__(self, bot: Gorenmu) -> None:
        self.bot = bot
        self.translations: Translations = Translations(bot, self)
        self.SessionsCaches: SessionsCaches = SessionsCaches(bot)
        self.StringTools: StringTools = StringTools()
        self._debugger_active = False
        self.limiter = RateLimiter()
        self.limiter.configure(bucket_path="irc:announce", max_calls=10, period=0.5)

    @commands.Component.guard()
    def is_dev(self, ctx: Context) -> bool:
        return Role.dev(ctx)

    @commands.command(name="debugger")
    async def debugger(self, ctx: Context, options: str | None = None):
        try:
            import debugpy

            if options and options.lower() == "off":
                if not debugpy.is_client_connected():
                    return self.translations.Exceptions.echo("::: Debugger is already offline :::")
                return self.translations.Exceptions.echo("::: Para desconectar, pare a sessão pelo próprio VS Code :::")

            if not debugpy.is_client_connected():
                with contextlib.suppress(RuntimeError):
                    debugpy.listen(("127.0.0.1", 5678))
                return self.translations.Exceptions.echo(
                    "::: Debugger ready on `127.0.0.1:5678` (Waiting for IDE to attach) :::"
                )

            return self.translations.Exceptions.echo("::: VS Code is currently attached to `127.0.0.1:5678` :::")

        except Exception as e:
            self.bot.log.error(e)
            return self.translations.Exceptions.echo(f"Debugger command error: `{e}`")

    @commands.command(name="nada", aliases=[])
    async def nada(self, ctx: Context, *, args: str = "") -> Response:  # NOQA
        return self.translations.Nada.nada(args + self.StringTools.inv_char())
        # return self.translations.Exceptions.echo(ctx, markov)

    # @commands.command(name="nada2", aliases=[])
    # async def nada2(self, ctx: Context, *, args: str) -> Response:
    #     channel = self.bot.channels[ctx.channel.name.lower()]
    #     user = ctx.user
    #     rows = await fetch_message_logs(ctx)
    #     # with open("texts.txt") as text:
    #     #     mensagens = text.readlines()
    #     # for msg in mensagens:
    #     #     await self.bot.MarkovProcessor.queue.async_q.put((msg, channel, user))
    #     for row in rows:
    #         try:
    #             user, success = await UserBot.get_or_create(id=row["user"].id, name=row["user"].name)
    #             if row['channel'].id not in [411010313, 926706091, 707980467, 54966942, 744028864, ]:
    #                 channel, success = await ChannelBot.get_or_create(user_id=row['channel'].id)
    #                 if channel not in self.bot.channels and not channel.removed:
    #                     channel.removed = True
    #                     await channel.save()
    #             else:
    #                 channel = await ChannelBot.get(user_id=row['channel'].id)
    #
    #             await self.bot.MarkovProcessor.queue.async_q.put((row['message_row'].content, channel, user))
    #         except Exception as e:
    #             print(e)
    #     markov = await self.bot.MarkovProcessor.generate(args, channel=channel)
    #     return self.translations.Exceptions.echo(ctx, markov)

    @commands.command(name="cookie_give", aliases=[])
    async def cookie_give(self, ctx: Context, name: str, quantidade: int) -> Response:
        translations = self.translations.CookieGive
        name = self.StringTools.str2name(name)
        from bot.models import User as DBUser

        user = await DBUser.get_or_none(name=name.lower())
        if not user:
            return self.translations.Exceptions.user_not_found_name(name)

        cookie, _ = await Cookies.get_or_create(user=user)
        await cookie.dev_give(quantidade)
        return translations.cookie_given(name=name, quantidade=quantidade)

    @commands.command(name="announce", aliases=[])
    async def announce(self, ctx: Context, channel: str, *, content: str) -> Response:
        translations = self.translations.Announce
        if channel.lower() == "all":
            targets = dict(ctx.bot.channels.all())
        else:
            target_channel = ctx.bot.channels.get_channel_by_name(channel)
            if not target_channel:
                return self.translations.Exceptions.channel_not_found(channel)
            targets = {channel.lower(): target_channel}

        for name, target in targets.items():
            partial_user = ctx.bot.create_partialuser(user_id=target.user_id, user_login=name)
            try:
                async with self.limiter.throttle("irc:announce"):
                    await partial_user.send_message(content, ctx.bot.bot_user)
            except Exception as e:
                ctx.bot.log.error(f"Announce failed on #{name}: {e}")

        return translations.announce()

    @commands.command(name="restart", aliases=[])
    async def restart(self, ctx: Context) -> Response:  # NOQA
        await self.bot.CommandHandler.teardown_all_commands()
        if venv_python := os.getenv("VIRTUAL_ENV"):
            python_executable = os.path.join(venv_python, "bin", "python")
        else:
            python_executable = sys.executable
        try:
            os.execv(python_executable, [python_executable, *sys.argv])
        except Exception as e:
            self.bot.log.error(e)
            return self.translations.Restart.unexpected_error(e)

    @commands.command(name="reload", aliases=[])
    async def reload(self, ctx: Context, command: str, *, extras="") -> Response:
        translations = self.translations.Reload

        reloader_map = {
            "tokens_handler": {
                "attr": "TokensHandler",
                "module": "bot.handlers.tokens_handler",
                "class": "TokensHandler",
                "args": [self.bot],
            },
            "channel_handler": {
                "attr": "ChannelHandler",
                "module": "bot.handlers.channel_handler",
                "class": "ChannelHandler",
                "args": [self.bot],
            },
            "lifecycle_handler": {
                "attr": "LifecycleHandler",
                "module": "bot.handlers.lifecycle_handler",
                "class": "LifecycleHandler",
                "args": [self.bot],
            },
            "command_handler": {
                "attr": "CommandHandler",
                "module": "bot.handlers.command_handler",
                "class": "CommandHandler",
                "args": [self.bot],
            },
            "context_handler": {
                "attr": "ContextHandler",
                "module": "bot.handlers.context_handler",
                "class": "ContextHandler",
                "args": [self.bot],
            },
            "markov_handler": {
                "attr": "MarkovProcessor",
                "module": "bot.utils.markov_tools",
                "class": "MarkovProcessor",
                "args": [self.bot],
            },
        }

        if command == "commands":
            await ctx.bot.CommandHandler.reload_cogs()
            return translations.commands_reloaded()

        if command == "all":
            Singleton.clear()
            results = []
            for key in ["translations", "commands", *reloader_map]:
                fake_ctx = await self.reload._callback(self, ctx, command=key)  # NOQA
                results.append(fake_ctx.response)
            return self.translations.Exceptions.echo(" ".join(results))

        if command in reloader_map:
            config: dict[str, Any] = reloader_map[command]
            try:
                await reload_component(
                    self.bot,
                    attr_name=config["attr"],
                    module_name=config["module"],
                    class_name=config["class"],
                    args=config.get("args", []),
                )
                return translations.module_reloaded(config["attr"])
            except Exception as e:
                ctx.bot.log.error(e)
                return translations.module_reloaded_error(config["attr"], e)

        if command == "translations":
            try:
                await self.bot.CommandHandler.lang_dict.reload(extras or 'all')
                await ctx.bot.CommandHandler.reload_cogs()
                return translations.module_reloaded("Translations")
            except Exception as e:
                ctx.bot.log.error(e)
                return translations.module_reloaded_error("Translations", e)

        command_to_reload = ctx.bot.get_command(command)
        if not command_to_reload:
            return translations.command_not_found(command)

        try:
            spec = importlib.util.find_spec(command_to_reload.module)
            if not spec or not spec.origin:
                return translations.command_error(command_to_reload.module)
            await ctx.bot.CommandHandler.load_command_module(Path(spec.origin).parent)
            return translations.command_reloaded(command)
        except Exception as e:
            ctx.bot.log.error(e)
            return translations.command_reloaded_error(command, e)


async def setup(bot: Gorenmu) -> None:
    await bot.add_component(AdminSmallCmds(bot))


async def teardown(bot: Gorenmu) -> None: ...  # NOQA


@dataclass
class User:
    id: int
    name: str


@dataclass
class Channel:
    id: int


@dataclass
class MessageLog:
    id: int
    content: str
    type: str
    created_at: datetime
    channel_id: int | None
    user_id: int


async def reload_component(bot_obj, attr_name: str, module_name: str, class_name: str, args: list | None = None):
    from bot.utils.reload_util import reload_and_get_authorized

    try:
        new_class = await reload_and_get_authorized(module_name, class_name)
        instance = new_class(*args) if args else new_class()
        old_instance = getattr(bot_obj, attr_name)
        if close_attr := getattr(old_instance, "close", None):
            if inspect.iscoroutinefunction(close_attr):
                if old_instance.__class__.__name__ != "LifecycleHandler":
                    await close_attr()
            else:
                close_attr()
        if teardown_attr := getattr(old_instance, "teardown", None):
            await teardown_attr()
        setattr(bot_obj, attr_name, instance)
        if start_attr := getattr(instance, "setup", None):
            await start_attr()
        bot_obj.log.info(f"Reloaded {attr_name} from {module_name}.{class_name}")
    except Exception as e:
        bot_obj.log.error(f"Error reloading {attr_name}: {e}")
        raise
