import logging
import os
import time
from datetime import datetime, timezone

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.contact import router as contact_router

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
)
logger = logging.getLogger("portfolio_backend")

APP_START_TIME = datetime.now(timezone.utc)
APP_START_PERF = time.perf_counter()

app = FastAPI()

# CORS — read allowed origins from env, default to "*" for local dev
_origins_raw = os.getenv("ALLOWED_ORIGINS", "*")
ALLOWED_ORIGINS = [o.strip() for o in _origins_raw.split(",") if o.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(contact_router)


@app.on_event("startup")
async def startup_event():
    # Render cold starts usually show up as a long gap between the process start log and the
    # first request. In the logs, compare the startup_utc timestamp here with the request logs and
    # the /health response to tell whether the app was just created or already warm.
    logger.info(
        "FastAPI application process started/restarted. startup_utc=%s uptime_seconds_at_start=0.000",
        APP_START_TIME.isoformat(),
    )


@app.get("/")
def root():
    return {"message": "Portfolio backend is running."}


@app.get("/health")
def health():
    now = datetime.now(timezone.utc)
    uptime_seconds = time.perf_counter() - APP_START_PERF
    return {
        "status": "ok",
        "timestamp": now.isoformat(),
        "startup_timestamp": APP_START_TIME.isoformat(),
        "uptime_seconds": round(uptime_seconds, 3),
    }
