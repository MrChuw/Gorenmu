from __future__ import annotations

import asyncio
import contextlib
import heapq
import time
from abc import ABC, abstractmethod
from collections.abc import Callable, Iterable
from datetime import timedelta
from typing import TYPE_CHECKING, Any

import aiohttp

from bot.utils.config import CacheType

if TYPE_CHECKING:
    from aiocache import SimpleMemoryCache
    from aiohttp_client_cache import CachedResponse, CachedSession

    from bot.bot import Gorenmu


def _run_sync(coro):
    try:
        loop = asyncio.get_running_loop()
    except RuntimeError:
        loop = None
    if loop is None:
        return asyncio.run(coro)
    else:
        try:
            return loop.run_until_complete(coro)
        except RuntimeError:
            import concurrent.futures

            with concurrent.futures.ThreadPoolExecutor(max_workers=1) as executor:
                future = executor.submit(lambda: asyncio.run(coro))
                return future.result()


class MemoryCacheCore:
    def __init__(self, ttl: timedelta = timedelta(hours=12)):
        from aiocache import Cache as aioCache

        self.cache: SimpleMemoryCache = aioCache(aioCache.MEMORY)  # ty:ignore[invalid-assignment]
        self.name_to_user_id: dict[str, int] = {}
        self.key_index: dict[str, set[str]] = {}
        self.ttl: float | int = ttl.total_seconds()
        self._scheduler = ExpiryScheduler(self._expire_callback)
        self.sync = SyncMemoryCache(self)

    def _expire_callback(self, key: str, namespace: str):
        if namespace in self.key_index:
            self.key_index[namespace].discard(key)
        try:
            uid = int(key)
        except ValueError:
            return
        for name, mapped in list(self.name_to_user_id.items()):
            if mapped == uid:
                del self.name_to_user_id[name]

    async def _set(self, key: str, value, ttl: float | int | None = None, namespace: str | int = "") -> None:
        ns = str(namespace)
        lifespan: int | float = ttl or self.ttl  # NOQA
        await self.cache.set(key=key, value=value, ttl=lifespan, namespace=ns)
        if ns:
            self.key_index.setdefault(ns, set()).add(key)
        self._scheduler.schedule(key, ns, lifespan)

    async def _multi_set(
        self, items: Iterable[tuple[str, Any]], ttl: float | int | None = None, namespace: str | int = ""
    ) -> None:
        ns = str(namespace)
        lifespan: int | float = ttl or self.ttl  # NOQA
        await self.cache.multi_set(pairs=items, ttl=lifespan, namespace=ns)
        if ns:
            self.key_index.setdefault(ns, set()).update(k for k, _ in items)
        for key, _ in items:
            self._scheduler.schedule(key, ns, lifespan)

    async def _set_map(
        self, key: str, value: Any, name: str, user_id: int, ttl: float | None = None, namespace: str | int = ""
    ) -> None:
        await self._set(key, value, ttl=ttl, namespace=namespace)
        self._map_name(name=name, user_id=user_id)

    async def _get(self, key: str, namespace: str | int = ""):
        namespace = namespace if isinstance(namespace, str) else str(namespace)
        return await self.cache.get(key=key, namespace=namespace)

    async def _multi_get(self, keys: Iterable[str], namespace: str | int = "") -> list[Any | None]:
        namespace = namespace if isinstance(namespace, str) else str(namespace)
        return await self.cache.multi_get(keys=keys, namespace=namespace)

    async def _delete(self, key: str, namespace: str | int = "") -> None:
        namespace = namespace if isinstance(namespace, str) else str(namespace)
        await self.cache.delete(key=key, namespace=namespace)
        if namespace in self.key_index:
            self.key_index[namespace].discard(key)

    def _map_name(self, name: str, user_id: int) -> None:
        self.name_to_user_id[name] = user_id

    def _get_id_by_name(self, name: str) -> int | None:
        return self.name_to_user_id.get(name)

    async def _get_by_name(self, name: str, namespace: str | int = ""):
        namespace = namespace if isinstance(namespace, str) else str(namespace)
        user_id = self._get_id_by_name(name)
        return None if user_id is None else await self._get(str(user_id), namespace=namespace)

    async def _list_name(self):
        return [v for uid in self.name_to_user_id.values() if (v := await self._get(str(uid)))]

    async def _list_key(self, namespace: str) -> list:
        keys = list(self.key_index.get(namespace, set()))
        return [await self._get(k, namespace=namespace) for k in keys]

    async def close(self):
        await self._scheduler.close()


class SyncMemoryCache:
    def __init__(self, instance: MemoryCacheCore):
        self._instance = instance

    def get(self, *args, **kwargs):
        return _run_sync(self._instance.get(*args, **kwargs))  # ty: ignore[unresolved-attribute]

    def set(self, *args, **kwargs):
        return _run_sync(self._instance.set(*args, **kwargs))  # ty: ignore[unresolved-attribute]

    def delete(self, *args, **kwargs):
        return _run_sync(self._instance.delete(*args, **kwargs))  # ty: ignore[unresolved-attribute]

    def get_by_name(self, *args, **kwargs):
        return _run_sync(self._instance.get_by_name(*args, **kwargs))  # ty: ignore[unresolved-attribute]

    def list(self, *args, **kwargs):
        return _run_sync(self._instance.list(*args, **kwargs))  # ty: ignore[unresolved-attribute]

    def multi_set(self, *args, **kwargs):
        return _run_sync(self._instance.multi_set(*args, **kwargs))  # ty: ignore[unresolved-attribute]

    def list_keys(self, *args, **kwargs):
        return _run_sync(self._instance.list_keys(*args, **kwargs))  # ty: ignore[unresolved-attribute]

    def close(self):
        return _run_sync(self._instance.close())


class BaseCachedSession(ABC):
    session: CachedSession
    extra_headers: dict[str, str]

    def __init__(
        self, bot: Gorenmu, useragent: str, cache_name: str | None = None, headers: dict[str, str] | None = None
    ):
        self.bot = bot
        self.upload_url = self.bot.config.ApisConfig.file_upload_url / "*"
        self.feridinha_url = self.bot.config.ApisConfig.feridinha_url / "*"
        self.shortener_url = self.bot.config.ApisConfig.shlink_url / "*"
        self.alias_url = self.bot.config.ApisConfig.alias_url / "*"

        self.timeout = aiohttp.ClientTimeout(total=240)
        self.headers = {
            "User-Agent": useragent,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,"
            "image/webp,image/png,image/svg+xml,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "DNT": "1",
            "Sec-GPC": "1",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1",
            "Sec-Fetch-Dest": "document",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-Site": "same-site",
            "Sec-Fetch-User": "?1",
            "Priority": "u=0, i",
            "Pragma": "no-cache",
            "Cache-Control": "no-cache",
        }
        if headers:
            self.headers = headers
        self.urls_expire_after = self.get_expiry_times()
        if not hasattr(self, "allowed_methods"):
            self.allowed_methods = ("GET", "HEAD", "POST")
        if not hasattr(self, "allowed_codes"):
            self.allowed_codes = (200, 301, 302)
        self.cache = self.create_cache_backend(cache_name or f"{self.__class__.__name__}_requests")
        if hasattr(self, "extra_headers"):
            extra_headers = self.extra_headers
            self.headers |= extra_headers
        if hasattr(self, "timeout"):
            self.timeout = self.timeout
        from aiohttp_client_cache import CachedSession

        self.session: CachedSession = CachedSession(cache=self.cache, headers=self.headers, timeout=self.timeout)

    @abstractmethod
    def get_expiry_times(self) -> dict:
        """Must be implemented by subclasses to set URL expiration times."""
        pass

    def create_cache_backend(self, cache_name: str = "Default-Cache"):
        """Abstract method to create the cache backend. Can be overridden."""
        if self.bot.config.DevelopmentConfig.test:
            from aiohttp_client_cache import CacheBackend

            return CacheBackend(
                cache_name=cache_name,
                urls_expire_after=self.get_expiry_times(),
                allowed_methods=self.allowed_methods,
                include_headers=True,
                allowed_codes=self.allowed_codes,
            )
        if self.bot.config.CacheConfig.type in [CacheType.REDIS, CacheType.VALKEY]:
            from aiohttp_client_cache import RedisBackend

            return RedisBackend(
                cache_name=f"{self.bot.config.CacheConfig.namespace}-{cache_name}",
                urls_expire_after=self.get_expiry_times(),
                allowed_methods=self.allowed_methods,
                include_headers=True,
                allowed_codes=self.allowed_codes,
            )
        else:
            from aiohttp_client_cache import SQLiteBackend

            return SQLiteBackend(
                cache_name=f"./data/cache/aiohttp-{cache_name}.db",
                urls_expire_after=self.get_expiry_times(),
                allowed_methods=self.allowed_methods,
                include_headers=True,
                allowed_codes=self.allowed_codes,
            )

    async def close(self):
        await self.session.close()

    @staticmethod
    async def get_not_cached(session: CachedSession, url: str) -> CachedResponse:
        async with session.disabled():
            await asyncio.sleep(0.2)
            response = await session.get(url, allow_redirects=True)
        return response  # NOQA # ty:ignore[invalid-return-type]


class ExpiryScheduler:
    def __init__(self, on_expire: Callable[[str, str], None]):
        self._heap: list[tuple[float, str, str]] = []
        self._wakeup = asyncio.Event()
        self._on_expire = on_expire
        self._task = asyncio.create_task(self._loop())

    def schedule(self, key: str, namespace: str, ttl: float | int):
        expire_at = time.monotonic() + ttl
        heapq.heappush(self._heap, (expire_at, namespace, key))
        if self._heap[0][0] == expire_at:
            self._wakeup.set()

    async def _loop(self):
        while True:
            if not self._heap:
                self._wakeup.clear()
                await self._wakeup.wait()
                continue

            expire_at, _namespace, _key = self._heap[0]
            now = time.monotonic()
            delay = expire_at - now
            if delay > 0:
                with contextlib.suppress(asyncio.TimeoutError):
                    self._wakeup.clear()
                    await asyncio.wait_for(self._wakeup.wait(), timeout=delay)
                    continue
            while self._heap and self._heap[0][0] <= time.monotonic():
                _, ns, k = heapq.heappop(self._heap)
                self._on_expire(k, ns)

    async def close(self):
        self._task.cancel()
        with contextlib.suppress(asyncio.CancelledError):
            await self._task
