import logging

from fastapi import FastAPI
from web_store_common.logging import setup_logging

setup_logging(service="shop-core", level="INFO")
logger = logging.getLogger(__name__)

app = FastAPI(title="shop-core")


@app.get("/health/live")
async def live() -> dict[str, str]:
    logger.info("liveness check")
    return {"status": "ok"}
