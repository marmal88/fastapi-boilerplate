import redis.asyncio as redis
from typing import Optional

from slowapi import Limiter
from slowapi.util import get_remote_address


redis_cache_pool: Optional[redis.Redis] = None
redis_queue_pool: Optional[redis.Redis] = None


######## REDIS CACHE #########
async def create_redis_cache_pool(url: str, password: str | None):
    """
    Creates connection for Caching (Standard DB 0)
    """
    global redis_cache_pool
    redis_cache_pool = redis.from_url(
        url, password=password, encoding="utf-8", decode_responses=True, db=0
    )


async def close_redis_cache_pool():
    global redis_cache_pool
    if redis_cache_pool:
        await redis_cache_pool.close()


async def get_redis_cache() -> Optional[redis.Redis]:
    return redis_cache_pool


######## RATE LIMITER #########
def create_rate_limiter(url: str):
    limiter = Limiter(
        key_func=get_remote_address,
        storage_uri=url,
        default_limits=["100 per minute"],  # Global default
    )
    return limiter


######## REDIS QUEUE #########
async def create_redis_queue_pool(url: str, password: str | None):
    """
    Creates connection for Queues (Standard DB 1)
    """
    global redis_queue_pool
    redis_queue_pool = redis.from_url(
        url, password=password, encoding="utf-8", decode_responses=True, db=1
    )


async def close_redis_queue_pool():
    global redis_queue_pool
    if redis_queue_pool:
        await redis_queue_pool.close()


async def get_redis_queue() -> Optional[redis.Redis]:
    return redis_queue_pool
