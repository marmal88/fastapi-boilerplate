import logging

import uvicorn
from fastapi import FastAPI

from src.core.logging import setup_logging
from src.core.config import settings
from src.api.v1.health import router

setup_logging()
LOGGER = logging.getLogger(__name__)

app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
)

app.include_router(router)

if __name__ == "__main__":
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)
