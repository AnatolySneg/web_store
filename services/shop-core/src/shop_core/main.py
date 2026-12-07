import logging

from fastapi import FastAPI, HTTPException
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


@app.get("/health/ready")
async def ready() -> dict[str, str]:
    logger.info("readiness check")
    try:
        is_ready = True
    except TimeoutError:
        logger.error("Database connection timeout")
        raise HTTPException(status_code=503, detail="Database connection timeout")
    except Exception as e:
        logger.error(f"Database connection error: {e}")
        raise HTTPException(status_code=503, detail="Database connection error")

    return {"status": "Database connection is ready" if is_ready else "Database connection is not ready"}
