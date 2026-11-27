from fastapi import FastAPI

app = FastAPI(title="shop-core")


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
