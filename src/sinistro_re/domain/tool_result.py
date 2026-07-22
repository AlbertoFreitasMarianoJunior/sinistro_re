"""Envelope comum de retorno das tools."""

from typing import Any

from pydantic import BaseModel, Field


class ToolResult(BaseModel):
    """Retorno seguro e auditável de uma integração."""

    ok: bool
    code: str
    message: str | None = None
    data: dict[str, Any] = Field(default_factory=dict)
    source: str
    mock: bool
    latency_ms: int | None = None
    correlation_id: str | None = None

