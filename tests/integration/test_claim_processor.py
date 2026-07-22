"""Jornadas completas com mocks, sem credenciais Gemini."""

import pytest

from sinistro_re.config.settings import Settings
from sinistro_re.domain.claim import ClaimFacts, ClaimSessionState
from sinistro_re.services.claim_processor import ClaimProcessor


def complete_facts() -> ClaimFacts:
    return ClaimFacts(
        equipment="TV",
        brand="Marca Sintética",
        model="Modelo X",
        occurred_at="2026-07-20 19:00",
        preceding_event="queda e retorno de energia",
        power_outage_or_return=True,
        surge_indication=True,
        storm=False,
        physical_signs="cheiro de queimado",
        other_equipment_affected=False,
    )


@pytest.mark.asyncio
async def test_grounded_mock_journey_routes_to_fast_track() -> None:
    processor = ClaimProcessor(Settings(_env_file=None))
    outcome = await processor.process(
        ClaimSessionState(
            original_report="Minha TV queimou após queda de energia",
            customer_id="CUST-MOCK-001",
            facts=complete_facts(),
        )
    )

    assert outcome.coverage_code == "RE-102"
    assert outcome.evidence_ids == ["MOCK-RE-102-001"]
    assert outcome.fast_track_eligible is True
    assert outcome.human_handoff_required is False
    assert outcome.correlation_id
    assert "sem aprovação" in outcome.dossier


@pytest.mark.asyncio
async def test_policy_without_coverage_routes_to_human() -> None:
    processor = ClaimProcessor(Settings(_env_file=None))
    outcome = await processor.process(
        ClaimSessionState(
            original_report="Minha TV queimou após retorno de energia",
            customer_id="CUST-MOCK-002",
            facts=complete_facts(),
        )
    )

    assert outcome.coverage_code is None
    assert outcome.evidence_ids
    assert outcome.decision_reason_codes == ["COVERAGE_NOT_CONTRACTED"]
    assert outcome.human_handoff_required is True


@pytest.mark.asyncio
async def test_incomplete_claim_never_classifies() -> None:
    outcome = await ClaimProcessor(Settings(_env_file=None)).process(
        ClaimSessionState(
            original_report="Minha TV queimou.",
            customer_id="CUST-MOCK-001",
            facts=ClaimFacts(equipment="TV"),
        )
    )

    assert outcome.coverage_code is None
    assert outcome.evidence_ids == []
    assert outcome.human_handoff_required is True

