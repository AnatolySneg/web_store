import logging

from fastapi import FastAPI
from web_store_common.logging import setup_logging
from web_store_common.middleware.request_id import RequestIdMiddleware

from shop_core.settings import Settings

settings = Settings()

setup_logging(service="shop-core", level=settings.log_level)
logger = logging.getLogger(__name__)

app = FastAPI(title="shop-core")
app.add_middleware(RequestIdMiddleware)


@app.get("/health/live")
async def live() -> dict[str, str]:
    logger.info("liveness check")
    return {"status": "ok"}
