import pytest_asyncio

from bot.cogs.lottery.commands.bet import BetCmd
from bot.cogs.lottery.commands.lottery import LotteryCmd
from bot.cogs.lottery.commands.routine import LotteryRoutineCmd


@pytest_asyncio.fixture
async def interact(mock_bot):
    return LotteryRoutineCmd(bot=mock_bot)


@pytest_asyncio.fixture
async def interact_lottery(mock_bot):
    return LotteryCmd(bot=mock_bot)
