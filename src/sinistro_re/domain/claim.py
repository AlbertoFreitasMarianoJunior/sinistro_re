"""Modelos do relato e estado da jornada."""

from typing import Any

from pydantic import BaseModel, Field


class ClaimFacts(BaseModel):
    """Fatos confirmados, sem inferências de cobertura."""

    equipment: str | None = None
    brand: str | None = None
    model: str | None = None
    occurred_at: str | None = None
    preceding_event: str | None = None
    power_outage_or_return: bool | None = None
    surge_indication: bool | None = None
    storm: bool | None = None
    physical_signs: str | None = None
    other_equipment_affected: bool | None = None


class ClaimSessionState(BaseModel):
    """Estado serializável da sessão usado pelo workflow."""

    original_report: str = ""
    facts: ClaimFacts = Field(default_factory=ClaimFacts)
    unknown_facts: list[str] = Field(default_factory=list)
    missing_fields: list[str] = Field(default_factory=list)
    questions_asked: list[str] = Field(default_factory=list)
    investigation_turns: int = 0
    customer_id: str | None = None
    policy_id: str | None = None
    product_code: str | None = None
    coverage_codes: list[str] = Field(default_factory=list)
    evidence_ids: list[str] = Field(default_factory=list)
    coverage_code: str | None = None
    coverage_name: str | None = None
    classification_confidence: float | None = None
    fast_track_eligible: bool | None = None
    decision_reason_codes: list[str] = Field(default_factory=list)
    human_handoff_required: bool = False
    routing_destination: str | None = None
    dossier: str = ""
    correlation_id: str = ""


class ClaimOutcome(BaseModel):
    """Resultado mínimo contratual definido pela spec."""

    original_report: str
    facts: dict[str, Any]
    unknown_facts: list[str]
    evidence_ids: list[str]
    coverage_code: str | None = None
    coverage_name: str | None = None
    classification_confidence: float | None = None
    fast_track_eligible: bool | None = None
    decision_reason_codes: list[str]
    human_handoff_required: bool
    dossier: str
    correlation_id: str

