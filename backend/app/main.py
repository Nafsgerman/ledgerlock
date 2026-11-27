from fastapi import FastAPI

from .db import get_client

app = FastAPI(title="Ledgerlock")


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "clickhouse": get_client().command("SELECT version()")}