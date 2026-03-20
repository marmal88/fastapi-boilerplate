import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware

from src.core.logging import setup_logging
from src.core.config import settings
from src.core.redis import (
    create_redis_cache_pool,
    create_redis_queue_pool,
    close_redis_cache_pool,
    close_redis_queue_pool,
    create_rate_limiter,
)
from src.api.v1.health import router as health_route

setup_logging()
LOGGER = logging.getLogger(__name__)

REDIS_URL = f"redis://{settings.REDIS_HOST}:{settings.REDIS_PORT}"


@asynccontextmanager
async def lifespan(app: FastAPI):
    if settings.ENABLE_REDIS:
        await create_redis_cache_pool(REDIS_URL, settings.REDIS_PASSWORD)
        await create_redis_queue_pool(REDIS_URL, settings.REDIS_PASSWORD)
    yield
    if settings.ENABLE_REDIS:
        await close_redis_cache_pool()
        await close_redis_queue_pool()


app = FastAPI(
    lifespan=lifespan,
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
    contact={"name": settings.CONTACT_NAME, "email": settings.CONTACT_EMAIL},
    license_info={"name": settings.LICENSE_NAME},
)

# ---- Rate Limiter ---- #
if settings.ENABLE_REDIS and settings.ENABLE_REDIS:
    limiter = create_rate_limiter(REDIS_URL)
    app.state.limiter = limiter
    app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
    app.add_middleware(SlowAPIMiddleware)

# ---- Routers ---- #
app.include_router(health_route)
