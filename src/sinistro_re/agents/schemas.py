"""Schemas estruturados dos agentes LLM."""

from typing import Any

from pydantic import BaseModel, Field


class InvestigationResult(BaseModel):
    """Saída do investigador por turno."""

    facts_extracted: dict[str, Any] = Field(default_factory=dict)
    missing_fields: list[str] = Field(default_factory=list)
    next_question: str
    investigation_complete: bool
    reason: str

