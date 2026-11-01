from __future__ import annotations

from typing import TYPE_CHECKING

from bot.ext import ChatMessage, Context, Response, commands
from bot.models import Cookies, User, Wedding
from bot.utils import Check, StringTools

from .translations import Translations

if TYPE_CHECKING:
    from bot.bot import Gorenmu


class MarryCmd(commands.CustomComponent):
    def __init__(self, bot: Gorenmu) -> None:
        self.bot = bot
        self.translations: Translations = Translations(bot, parent=self)
        self.StringTools: StringTools = StringTools()

    @commands.command(name="marry", aliases=[])
    @commands.cooldown(rate=1, per=10, key=commands.BucketType.user)
    @commands.guard(Check.cookie_check)
    async def marry(self, ctx: Context, *, name: str = "") -> Response:
        translations = self.translations.Marry
        pedido_wedding = None
        max_weddings: int = 10
        cookies_ring: int = 50

        name: str = self.StringTools.str2name(name)
        if name == ctx.bot.bot_user.name:
            return translations.bot()
        if name == ctx.author.name:
            return translations.yourself()

        pedinte: User = ctx.user
        user_2 = await User.get_user_or_none(ctx, self.translations, name=name)
        if not user_2:
            return translations.user_not_found(name)

        pedinte_wedding = [
            await Wedding.filter(user_1=pedinte, active_marriage=True),
            await Wedding.filter(user_2=pedinte, active_marriage=True),
        ]
        if user_2 is not None:
            pedido_wedding = [
                await Wedding.filter(user_1=user_2, active_marriage=True),
                await Wedding.filter(user_2=user_2, active_marriage=True),
            ]

        if someone := await ctx.bot.cache.get(f"{ctx.author.name}", namespace="marry"):
            return translations.proposal_already_in_progress(
                someone,
            )
        elif someone := await ctx.bot.cache.get(f"{name}", namespace="marry"):
            return translations.someone_arrived_first(
                someone,
                name,
            )
        elif len(pedinte_wedding) >= max_weddings:
            return translations.author_limit_reached(
                max_weddings,
            )
        elif await Wedding.filter(user_1=pedinte, user_2=user_2, active_marriage=True) or await Wedding.filter(
            user_1=user_2, user_2=pedinte, active_marriage=True
        ):
            return translations.already_married(
                max_weddings,
            )
        elif pedido_wedding and len(pedido_wedding) >= max_weddings:
            return translations.limit_reached(
                name,
                max_weddings,
            )
        elif (cookie := (await Cookies.filter(user=pedinte))[0]).stocked < cookies_ring:
            return translations.not_enough_cookies(
                cookies_ring - cookie.stocked,
            )
        else:
            await ctx.bot.cache.set(f"{name}", ctx.author.name, ttl=180, namespace="marry")
            await ctx.simple_response(ctx, translations.proposal_message().format(name))

            try:
                msg = await self.bot.CommandHandler.wait_for_message(
                    predicate=self.generic_wait, timeout=180, ctx=ctx, target_name=user_2.name
                )

                response = await choose(
                    ctx=ctx, message=msg, cookie=cookie, pedinte=pedinte, pedido=user_2, translations=self.translations
                )
                return response
            except TimeoutError:
                return translations.timeout()

    @commands.command(name="marryage", aliases=["ma", "married"])
    async def marryage(self, ctx: Context, name: str, opcao: str = "") -> Response:
        translations = self.translations.MarryAge
        name: str = self.StringTools.str2name(name)
        if name == ctx.bot.bot_user.name:
            return translations.bot()

        option = opcao.strip().lower() if opcao else ""
        divorced_requested = option in {"divorcios", "divórcios", "divorciados", "divorces", "divorce"}
        if not divorced_requested and option not in {"", "casamentos", "casamento", "marriages", "marriage"}:
            return translations.invalid_option(option)

        user = await User.get_user_or_none(ctx, self.translations, name=name)
        if not user:
            return translations.user_not_found(name)

        weddings = list(await Wedding.filter(user_1=user)) + list(await Wedding.filter(user_2=user))
        if divorced_requested:
            response_list = await weddings_divorced(ctx, name, user, weddings, self.translations)
            if not response_list:
                return translations.no_divorces(name)
        else:
            response_list = await weddings_married(ctx, name, user, weddings, self.translations)
            if not response_list:
                return translations.not_married(name)

        return translations.response("\n".join(response_list))

    @commands.command(name="divorce", aliases=["divorciar"])
    async def divorce(self, ctx: Context, *, name: str = "") -> Response:
        translations = self.translations.Divorce
        name: str = self.StringTools.str2name(name)
        if name == self.bot.bot_user.name:
            return translations.bot()
        elif name == ctx.author.name:
            return translations.yourself()
        elif not (
            await Wedding.filter(user_1=ctx.author.id, active_marriage=True).first()
            or await Wedding.filter(user_2=ctx.author.id, active_marriage=True).first()
        ):
            return translations.not_married()
        elif not (user := await User.get_or_none(name=name)):
            return translations.user_not_found(name=name)
        elif (
            wedding := await Wedding.filter(user_1=ctx.author.id, user_2=user.id, active_marriage=True).first()
            or await Wedding.filter(user_1=user.id, user_2=ctx.author.id, active_marriage=True).first()
        ):
            await wedding.divorce(user_id=int(ctx.author.id))
            return translations.divorce(name=user.name)
        else:
            return translations.wrong_person(name=user.name)

    async def generic_wait(self, ctx: Context, payload: ChatMessage, target_name: str) -> bool:
        # return True
        if payload.chatter.id == str(object=ctx.bot.bot_id) or payload.source_broadcaster is not None:
            return False
        if payload.broadcaster.name != ctx.channel.name:
            return False
        if not ctx.bot.ChannelHandler.is_online_sync(payload):
            return False
        if payload.text.lower() not in self.translations.GenericWait.accept() + self.translations.GenericWait.reject():
            return False
        return payload.chatter.name == target_name


async def setup(bot: Gorenmu) -> None:
    await bot.add_component(MarryCmd(bot))


async def teardown(bot: Gorenmu) -> None: ...  # NOQA


async def choose(
    ctx: Context,
    message: ChatMessage,
    cookie: Cookies,
    pedinte: User,
    pedido: User,
    translations: Translations,
) -> Response:
    if message.text.lower() in translations.GenericWait.accept():
        if name := await ctx.bot.cache.get(f"{message.chatter.name}", namespace="marry"):
            if cookie.stocked < 0:
                await marry_delete(ctx, message)
                return translations.Marry.not_enough_cookies2(
                    name,
                )
            else:
                await Wedding.create(user_1=pedinte, user_2=pedido, active_marriage=True)
                cookie.stocked -= 50
                await cookie.save()
                await marry_delete(ctx, message)
                return translations.Marry.proposal_accept(pedido.name, name)
        else:
            return translations.Marry.no_proposal()

    if message.text.lower() in translations.GenericWait.reject():
        if name := await ctx.bot.cache.get(f"{message.chatter.name}", namespace="marry"):
            await marry_delete(ctx, message)
            return translations.Marry.proposal_denied(message.chatter.name, name)
        else:
            return translations.Marry.no_proposal()

    return translations.Marry.no_proposal()


async def marry_delete(ctx: Context, message: ChatMessage) -> None:
    await ctx.bot.cache.delete(f"{message.chatter.name}", namespace="marry")


async def wedding_partner(wedding: Wedding, user: User) -> User | None:
    """Return the partner (the other user) of the given user in a wedding, or None if the user is not a part."""
    if wedding.user_1_id == user.id and wedding.user_2_id != user.id:
        return await wedding.user_2
    if wedding.user_2_id == user.id and wedding.user_1_id != user.id:
        return await wedding.user_1
    return None


async def weddings_married(
    ctx: Context, name: str, user: User, weddings: list[Wedding], translations: Translations
) -> list[str]:
    response_list = []
    humanize = translations.SupportTools.TimeTools.Humanize(ctx.user.language)
    for wedding in weddings:
        if not wedding.active_marriage or not (partner := await wedding_partner(wedding, user)):
            continue
        timeago = humanize.created_a_time(wedding.created_at)
        response_list.append(translations.MarryAge.married(name, partner.name, timeago))
    return response_list


async def weddings_divorced(
    ctx: Context, name: str, user: User, weddings: list[Wedding], translations: Translations
) -> list[str]:
    response_list = []
    humanize = translations.SupportTools.TimeTools.Humanize(ctx.user.language)
    for wedding in weddings:
        if wedding.active_marriage or not (partner := await wedding_partner(wedding, user)):
            continue
        partner2 = partner.name if wedding.who_separated == partner.id else name
        timeago = humanize.created_a_time(wedding.created_at)
        response_list.append(translations.MarryAge.divorced(name, partner.name, timeago, partner2))
    return response_list
