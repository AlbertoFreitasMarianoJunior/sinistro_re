"""Saída estruturada do classificador."""

from typing import Literal

from pydantic import BaseModel, Field


class ClassificationResult(BaseModel):
    """Classificação sempre vinculada a evidências recuperadas."""

    classification_status: Literal["classified", "insufficient_evidence", "ambiguous"]
    candidate_coverage_code: str | None = None
    candidate_coverage_name: str | None = None
    confidence: float = Field(ge=0, le=1)
    evidence_ids: list[str] = Field(default_factory=list)
    reasoning_summary: str
    missing_information: list[str] = Field(default_factory=list)

