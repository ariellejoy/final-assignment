# app/auth/redis.py

import time
import redis.asyncio as redis

from app.core.config import get_settings

settings = get_settings()


async def get_redis():
    """Get or create the asynchronous Redis connection."""

    if not hasattr(get_redis, "redis"):
        get_redis.redis = redis.from_url(
            settings.REDIS_URL or "redis://localhost:6379/0",
            decode_responses=True
        )

    return get_redis.redis


async def add_to_blacklist(jti: str, exp: int):
    """
    Add a token JTI to the blacklist until its expiration.

    Args:
        jti: Unique JWT identifier.
        exp: JWT expiration timestamp (Unix timestamp).
    """

    redis_client = await get_redis()

    remaining_time = int(exp - time.time())

    if remaining_time > 0:
        await redis_client.set(
            f"blacklist:{jti}",
            "1",
            ex=remaining_time
        )


async def is_blacklisted(jti: str) -> bool:
    """Check whether a JWT identifier has been revoked."""

    redis_client = await get_redis()

    return bool(
        await redis_client.exists(f"blacklist:{jti}")
    )


async def close_redis():
    """Close the Redis connection during application shutdown."""

    if hasattr(get_redis, "redis"):
        await get_redis.redis.aclose()
        delattr(get_redis, "redis")