import pytest_asyncio

from bot.cogs.lottery.commands.bet import BetCmd
from bot.cogs.lottery.commands.lottery import LotteryCmd


@pytest_asyncio.fixture
async def interact(mock_bot):
    return BetCmd(bot=mock_bot)


@pytest_asyncio.fixture
async def interact_lottery(mock_bot):
    return LotteryCmd(bot=mock_bot)
