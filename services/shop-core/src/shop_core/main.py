from fastapi import FastAPI

app = FastAPI(title="shop-core")


@app.get("/health/live")
async def live() -> dict[str, str]:
    return {"status": "ok"}
