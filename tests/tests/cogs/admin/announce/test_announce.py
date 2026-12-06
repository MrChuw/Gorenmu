import pytest

from bot.ext import Response
from tests.helpers.mock_classes import MockContext
from tests.tests.cogs.admin.announce.test_params import Params


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, helper, usage", Params.decorators)
async def test_decorators(interact, mock_context: MockContext, lang: str, helper: str, usage: str):
    await mock_context.prepare_context(lang, interact=interact)
    mock_context.Asserter.assert_string(interact.translations.Announce.deco_usage("+"), usage)
    mock_context.Asserter.assert_string(interact.translations.Announce.deco_helper("+"), helper)


@pytest.mark.asyncio
@pytest.mark.parametrize("lang, expected, canal, content", Params.announce)
async def test_announce_all(
    interact, mock_context: MockContext, mock_bot, lang: str, expected: str, canal: str, content: str
):
    await mock_context.prepare_context(lang, interact=interact)
    async with mock_context.MockBuilder.Bot.create_partialuser() as patched:
        response: Response = await interact.announce._callback(
            self=interact, ctx=mock_context, channel=canal, content=content
        )
    senders = patched.patched.announce_senders
    assert set(senders) == set(mock_bot.channels.all())
    for sender in senders.values():
        sender.assert_awaited_once_with(content, mock_bot.bot_user)
    mock_context.Asserter.assert_string(response.response, expected)
    mock_context.Asserter.assert_boolean(response.success, True)


@pytest.mark.asyncio
async def test_announce_single_channel(interact, mock_context: MockContext, mock_bot):
    await mock_context.prepare_context("en", interact=interact)
    target = next(iter(mock_bot.channels.all()))
    async with mock_context.MockBuilder.Bot.create_partialuser() as patched:
        response: Response = await interact.announce._callback(
            self=interact, ctx=mock_context, channel=target, content="hi"
        )
    senders = patched.patched.announce_senders
    assert list(senders) == [target]
    senders[target].assert_awaited_once_with("hi", mock_bot.bot_user)
    mock_context.Asserter.assert_boolean(response.success, True)


@pytest.mark.asyncio
async def test_announce_unknown_channel(interact, mock_context: MockContext, mock_bot):
    await mock_context.prepare_context("en", interact=interact)
    async with mock_context.MockBuilder.Bot.create_partialuser() as patched:
        response: Response = await interact.announce._callback(
            self=interact, ctx=mock_context, channel="does_not_exist_xyz", content="hi"
        )
    senders = patched.patched.announce_senders
    assert not senders
    mock_context.Asserter.assert_boolean(response.success, False)


@pytest.mark.asyncio
async def test_announce_continues_after_failure(interact, mock_context: MockContext, mock_bot):
    await mock_context.prepare_context("en", interact=interact)
    channels = list(mock_bot.channels.all())
    async with mock_context.MockBuilder.Bot.create_partialuser(
        send_message_side_effects={channels[0]: RuntimeError("boom")}
    ) as patched:
        response: Response = await interact.announce._callback(
            self=interact, ctx=mock_context, channel="all", content="hi"
        )
    senders = patched.patched.announce_senders
    assert set(senders) == set(channels)
    mock_context.Asserter.assert_boolean(response.success, True)
