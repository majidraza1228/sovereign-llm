from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Sovereign LLM", version="0.1.0")


class HealthResponse(BaseModel):
    status: str
    model: str


@app.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    return HealthResponse(status="ok", model="not-loaded")
