import json
import functools
from fastapi import Request
from src.core import redis as redis_service


def cache(key_prefix: str, seconds: int = 60):
    """
    Custom decorator to cache endpoint responses in Redis.
    """

    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            request = kwargs.get("request") or next(
                (arg for arg in args if isinstance(arg, Request)), None
            )
            if not request:
                return await func(*args, **kwargs)

            cache_key = f"key_prefix:{request.url.path}:{request.url.query}"

            redis = redis_service.redis_cache_pool
            if redis:
                cached_data = await redis.get(cache_key)
                if cached_data:
                    return json.loads(cached_data)

            response_data = await func(*args, **kwargs)

            if redis:
                await redis.set(cache_key, json.dumps(response_data), ex=seconds)

            return response_data

        return wrapper

    return decorator
