"""Resultado determinístico de elegibilidade."""

from pydantic import BaseModel, Field


class EligibilityResult(BaseModel):
    """Decisão Fast Track retornada por regra/tool, nunca pelo LLM."""

    eligible: bool
    reason_codes: list[str] = Field(default_factory=list)
    missing_requirements: list[str] = Field(default_factory=list)

