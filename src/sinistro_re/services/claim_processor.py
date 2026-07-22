"""Jornada mock completa para testes sem invocação de modelo."""

import json
from uuid import uuid4

from sinistro_re.config.settings import Settings
from sinistro_re.domain.claim import ClaimOutcome, ClaimSessionState
from sinistro_re.repositories.coverage_repository import CoverageRepository
from sinistro_re.repositories.mock_coverage_repository import MockCoverageRepository
from sinistro_re.tools.common import PROJECT_ROOT
from sinistro_re.tools.required_fields import ELECTRICAL_DAMAGE_REQUIRED_FIELDS


class ClaimProcessor:
    """Executa gates determinísticos do MVP com fontes sintéticas."""

    def __init__(
        self,
        settings: Settings,
        coverage_repository: CoverageRepository | None = None,
    ) -> None:
        self.settings = settings
        self.coverage_repository = coverage_repository or MockCoverageRepository()

    async def process(self, state: ClaimSessionState) -> ClaimOutcome:
        """Processa um estado já investigado e retorna o contrato final."""
        if not state.correlation_id:
            state.correlation_id = str(uuid4())

        facts = state.facts.model_dump()
        state.missing_fields = [
            field for field in ELECTRICAL_DAMAGE_REQUIRED_FIELDS if facts.get(field) is None
        ]
        if state.missing_fields:
            state.human_handoff_required = True
            state.routing_destination = "human_handoff"
            state.decision_reason_codes = ["INSUFFICIENT_EVIDENCE"]
            state.dossier = self._dossier(
                state, "Investigação incompleta; encaminhado para humano."
            )
            return self._outcome(state)

        policy = self._get_policy(state.customer_id)
        if policy is None:
            state.human_handoff_required = True
            state.routing_destination = "human_handoff"
            state.decision_reason_codes = ["POLICY_NOT_FOUND"]
            state.dossier = self._dossier(state, "Apólice não localizada; encaminhado para humano.")
            return self._outcome(state)

        state.policy_id = str(policy["policy_id"])
        state.product_code = str(policy["product_code"])
        coverage_codes = policy["coverage_codes"]
        if not isinstance(coverage_codes, list):
            raise TypeError("Fixture de apólice possui coverage_codes inválido")
        state.coverage_codes = [str(code) for code in coverage_codes]
        query = " ".join(
            str(value) for value in [state.original_report, *facts.values()] if value is not None
        )
        matches = await self.coverage_repository.search(query, state.product_code, top_k=3)
        if not matches:
            state.human_handoff_required = True
            state.routing_destination = "human_handoff"
            state.classification_confidence = 0.0
            state.decision_reason_codes = ["RAG_NO_MATCH"]
            state.dossier = self._dossier(state, "Sem regra recuperada; encaminhado para humano.")
            return self._outcome(state)

        best = matches[0]
        state.evidence_ids = [str(best["evidence_id"])]
        state.classification_confidence = float(best["score"])
        candidate_code = str(best["coverage_code"])
        contracted = candidate_code in state.coverage_codes
        confident = (
            state.classification_confidence
            >= self.settings.classification_confidence_threshold
        )

        if not confident or not contracted:
            state.human_handoff_required = True
            state.routing_destination = "human_handoff"
            state.decision_reason_codes = [
                "LOW_CLASSIFICATION_CONFIDENCE" if not confident else "COVERAGE_NOT_CONTRACTED"
            ]
            state.dossier = self._dossier(
                state, "Classificação não confirmada; encaminhado para humano."
            )
            return self._outcome(state)

        state.coverage_code = candidate_code
        state.coverage_name = str(best["coverage_name"])
        state.fast_track_eligible = True
        state.decision_reason_codes = ["FT_RULE_001"]
        state.human_handoff_required = False
        state.routing_destination = "fast_track"
        state.dossier = self._dossier(
            state, "Elegível ao roteamento Fast Track sintético; sem aprovação de indenização."
        )
        return self._outcome(state)

    @staticmethod
    def _get_policy(customer_id: str | None) -> dict[str, object] | None:
        path = PROJECT_ROOT / "tests" / "fixtures" / "policy" / "policies.json"
        policies: list[dict[str, object]] = json.loads(path.read_text(encoding="utf-8"))
        return next((item for item in policies if item["customer_id"] == customer_id), None)

    @staticmethod
    def _dossier(state: ClaimSessionState, routing_summary: str) -> str:
        equipment = state.facts.equipment or "equipamento não informado"
        return (
            f"Cliente relatou: {state.original_report}. Bem informado: {equipment}. "
            f"Evidências: {', '.join(state.evidence_ids) or 'nenhuma'}. {routing_summary}"
        )

    @staticmethod
    def _outcome(state: ClaimSessionState) -> ClaimOutcome:
        return ClaimOutcome(
            original_report=state.original_report,
            facts=state.facts.model_dump(),
            unknown_facts=state.unknown_facts,
            evidence_ids=state.evidence_ids,
            coverage_code=state.coverage_code,
            coverage_name=state.coverage_name,
            classification_confidence=state.classification_confidence,
            fast_track_eligible=state.fast_track_eligible,
            decision_reason_codes=state.decision_reason_codes,
            human_handoff_required=state.human_handoff_required,
            dossier=state.dossier,
            correlation_id=state.correlation_id,
        )
