import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.contact import router as contact_router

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


@app.get("/")
def root():
    return {"message": "Portfolio backend is running."}