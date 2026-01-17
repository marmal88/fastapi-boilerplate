from fastapi import FastAPI

import logging
from src.core.logging import setup_logging

setup_logging()
logger = logging.getLogger(__name__)

app = FastAPI(
    title="boilerplate bolts included API",
    description="""
    """,
    version="0.1.0",
)

logger.info("This is an info message")
logger.debug("this is a debug msgs")
