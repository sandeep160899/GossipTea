from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .db import Base, engine
from .routers import menu, orders, payments, reports
from .utils import get_settings

settings = get_settings()

app = FastAPI(title="Gossip Tea POS API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)


@app.get("/health")
def healthcheck():
    return {"ok": True}


app.include_router(menu.router)
app.include_router(orders.router)
app.include_router(payments.router)
app.include_router(reports.router)
