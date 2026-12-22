import asyncio
import datetime
import logging
import os
from unittest.mock import MagicMock, patch

import pytest
import pytest_asyncio
import twitchio
from twitchio.web import StarletteAdapter

from bot.bot import Gorenmu
from bot.utils.config import Config
from tests.helpers.cached_sessions import SessionsCaches
from tests.helpers.fake_db_data import create_fake_db
from tests.helpers.mock_classes import MockContext


@pytest.fixture(autouse=True)
def silence_tortoise_logs():
    logging.getLogger("tortoise").setLevel(logging.WARNING)


class FilterOutConduitWarnings(logging.Filter):
    def filter(self, record):
        return "conduit_id" not in record.getMessage()


@pytest.fixture(autouse=True)
def filter_twitchio_conduit_warnings():
    logger = logging.getLogger("twitchio.client")
    logger.addFilter(FilterOutConduitWarnings())


@pytest_asyncio.fixture(autouse=True)
async def suppress_twitchio_websockets():
    original_init = twitchio.client.Client.__init__

    def mock_init(self, *args, **kwargs):
        original_init(self, *args, **kwargs)
        self._websockets = {}

    async def mock_close(self, **options):
        pass

    async def mock_close_sockets(self):
        # AutoClient.close overrides Client.close in the MRO and calls this first;
        # with no conduit sockets it does asyncio.wait([]) and logs a noisy warning.
        pass

    with (
        patch.object(twitchio.client.Client, "__init__", mock_init),
        patch.object(twitchio.client.Client, "close", mock_close),
        patch.object(twitchio.client.AutoClient, "_close_sockets", mock_close_sockets),
    ):
        yield


@pytest.fixture
def mock_context(mock_bot):
    return MockContext("username", 12345, "channelname", 123456, mock_bot)  # NOQA


@pytest_asyncio.fixture
async def mock_bot():
    adapter: StarletteAdapter = StarletteAdapter(host="0.0.0.0")
    DEBUG = os.getenv("DEBUG", "1") == "1"  # NOQA
    Configs = Config(os.path.join(os.path.dirname(__file__), "test_config.toml"), True)  # NOQA

    if DEBUG:
        log = logging.getLogger()
        twitchio.utils.setup_logging(level=logging.INFO)
    else:
        from loguru import logger as log

        from bot.logger import InterceptHandler

        twitchio.utils.setup_logging(handler=InterceptHandler(), level=logging.INFO)
    bot = Gorenmu(configs=Configs, case_insensitive=True, log=log, adapter=adapter, mock=True)
    bot.bot_user = MagicMock()
    bot.bot_user.name = "bot_name"
    bot.bot_user.display_name = "bot_name"
    bot.dev_user = MagicMock()
    bot.dev_user.name = "dev_name"
    bot.dev_user.display_name = "dev_name"
    bot.tests_sessions = SessionsCaches(bot)
    bot.boot = datetime.datetime(2025, 8, 7, 17, 5, 55, tzinfo=datetime.UTC)
    await bot.DatabaseHandler.setup_database()
    await bot.LifecycleHandler.setup()
    await bot.LifecycleHandler.setup_internal()
    await create_fake_db(bot)

    yield bot

    await bot.close()
    await bot.tests_sessions.close_all_sessions()
    # bot.MarkovTask.cancel()
    # with contextlib.suppress(asyncio.CancelledError):
    #     await bot.MarkovTask

    from tortoise import Tortoise

    if Tortoise._inited:
        await Tortoise.close_connections()
    tasks = [t for t in asyncio.all_tasks() if t is not asyncio.current_task()]
    for task in tasks:
        task.cancel()

    if tasks:
        await asyncio.gather(*tasks, return_exceptions=True)

    ...
