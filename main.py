import time

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from opentelemetry import trace
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor

import otel_trace

origins = [
    "http://localhost:3001"
]

app = FastAPI(
    title="FastAPI + OpenTelemetry Demo",
    description="A production-ready FastAPI app with full OTel instrumentation.",
    version="1.0.0",
#    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins
)

# Instrument FastAPI — automatically traces every request/response
FastAPIInstrumentor.instrument_app(app)

# Get a tracer for creating custom spans
tracer = trace.get_tracer(__name__)


# ── Fake DB ───────────────────────────────────────────────────────────────────
FAKE_DB: dict[int, dict] = {
    1: {"id": 1, "name": "Alice", "email": "alice@example.com"},
    2: {"id": 2, "name": "Bob",   "email": "bob@example.com"},
}


# ── Routes ────────────────────────────────────────────────────────────────────
@app.get("/")
async def root():
    """Health check / root endpoint."""

    with tracer.start_as_current_span("db.fetch_user") as span:
        span.set_attribute("db.user_id", "froylan.multi")
        span.set_attribute("db.operation", "SELECT")
        time.sleep(10)
    return {"status": "ok", "message": "FastAPI + OpenTelemetry is running"}
