"""Campos requeridos para a investigação do cenário MVP."""

from google.adk.agents import Context as ToolContext

from sinistro_re.domain.tool_result import ToolResult
from sinistro_re.tools.common import correlation_id_from

ELECTRICAL_DAMAGE_REQUIRED_FIELDS = [
    "equipment",
    "occurred_at",
    "preceding_event",
    "power_outage_or_return",
    "storm",
    "physical_signs",
    "other_equipment_affected",
]


async def get_required_claim_fields(
    scenario: str, tool_context: ToolContext
) -> dict[str, object]:
    """Retorna campos sintéticos do MVP, sem reproduzir regra real de cobertura."""
    fields = ELECTRICAL_DAMAGE_REQUIRED_FIELDS if scenario == "equipment_failure" else []
    result = ToolResult(
        ok=bool(fields),
        code="OK" if fields else "SCENARIO_NOT_SUPPORTED",
        data={"required_fields": fields, "synthetic": True},
        source="mock",
        mock=True,
        correlation_id=correlation_id_from(tool_context),
    )
    return result.model_dump()
