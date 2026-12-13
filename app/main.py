import os

from fastapi import FastAPI
import redis
from pymongo import MongoClient
from sqlalchemy import text

from app.db import engine as mysql_engine
from app.routers import chat

app = FastAPI(title="LLM Gateway")

app.include_router(chat.router)

redis_client = redis.from_url(os.environ["REDIS_URL"])
mongo_client = MongoClient(os.environ["MONGO_URL"])


@app.get("/")
def root():
    return {"status": "ok"}


@app.get("/health")
def health():
    checks = {}

    try:
        with mysql_engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        checks["mysql"] = "up"
    except Exception as exc:  # noqa: BLE001
        checks["mysql"] = f"down: {exc}"

    try:
        redis_client.ping()
        checks["redis"] = "up"
    except Exception as exc:  # noqa: BLE001
        checks["redis"] = f"down: {exc}"

    try:
        mongo_client.admin.command("ping")
        checks["mongodb"] = "up"
    except Exception as exc:  # noqa: BLE001
        checks["mongodb"] = f"down: {exc}"

    return checks
