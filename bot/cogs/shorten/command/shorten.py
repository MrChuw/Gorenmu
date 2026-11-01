from __future__ import annotations

import urllib.parse
from typing import TYPE_CHECKING

from urlextract import URLExtract

from bot.ext import Context, Response, commands
from bot.utils import SessionsCaches, UploadThings

from .translations import Translations

if TYPE_CHECKING:
    from bot.bot import Gorenmu


class ShortenCmd(commands.CustomComponent):
    def __init__(self, bot: Gorenmu) -> None:
        self.bot = bot
        self.translations: Translations = Translations(bot, self)
        self.UploadThings: UploadThings = UploadThings(bot)
        self.SessionsCaches: SessionsCaches = SessionsCaches(bot)

    @staticmethod
    def prepare_links(raw_links: list[str | tuple]) -> list[str]:
        links: list[str] = []
        for raw in raw_links:
            link = raw[0] if raw and isinstance(raw, tuple) else raw
            if not link:
                continue
            if not urllib.parse.urlsplit(link).scheme:
                link = f"https://{link}"
            links.append(link)
        return links

    @commands.command(name="shorten", aliases=["short"])
    async def shorten(self, ctx: Context, *, content) -> Response:
        raw_links = URLExtract().find_urls(text=content)
        links = self.prepare_links(raw_links)
        if not links:
            return self.translations.Shorten.no_urls()
        session = self.SessionsCaches.Shorten.session

        if len(links) > 1:
            link = ""
            for url in links:
                short = await self.UploadThings.shortener(url, ["shortener"], session)
                if not short:
                    fake_exc = self.translations.SupportTools.fake_stacktrace(
                        f"External shortener API failed for: {url}"
                    )
                    await self.bot.CommandHandler.send_bug(ctx, fake_exc)
                    return self.translations.Shorten.api_erro()
                link += f"{short} "
            return self.translations.Shorten.urls(link)
        else:
            short = await self.UploadThings.shortener(links[0], ["shortener"], session)
            if short:
                return self.translations.Shorten.url(short)
            fake_exc = self.translations.SupportTools.fake_stacktrace(f"External shortener API failed for: {links[0]}")
            await self.bot.CommandHandler.send_bug(ctx, fake_exc)
            return self.translations.Shorten.api_erro()


async def setup(bot: Gorenmu) -> None:
    await bot.add_component(ShortenCmd(bot))


async def teardown(bot: Gorenmu) -> None: ...  # NOQA
