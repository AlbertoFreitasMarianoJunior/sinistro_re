"""Consulta mock-first do contexto mínimo de apólice."""

import json
from time import perf_counter

from google.adk.agents import Context as ToolContext

from sinistro_re.config.settings import get_settings
from sinistro_re.domain.tool_result import ToolResult
from sinistro_re.tools.common import PROJECT_ROOT, correlation_id_from


async def get_policy_context(
    customer_id: str, tool_context: ToolContext
) -> dict[str, object]:
    """Obtém produto, vigência lógica e coberturas contratadas sintéticas."""
    started = perf_counter()
    settings = get_settings()
    if settings.tool_mode != "mock":
        raise NotImplementedError("Integração real de apólice não habilitada")
    path = PROJECT_ROOT / "tests" / "fixtures" / "policy" / "policies.json"
    policies: list[dict[str, object]] = json.loads(path.read_text(encoding="utf-8"))
    policy = next((item for item in policies if item["customer_id"] == customer_id), None)
    result = ToolResult(
        ok=policy is not None,
        code="OK" if policy else "POLICY_NOT_FOUND",
        data=policy or {},
        source="mock",
        mock=True,
        latency_ms=round((perf_counter() - started) * 1000),
        correlation_id=correlation_id_from(tool_context),
    )
    return result.model_dump()
