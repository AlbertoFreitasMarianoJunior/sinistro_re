"""Consulta mock-first do perfil mínimo do cliente."""

import json
from time import perf_counter

from google.adk.agents import Context as ToolContext

from sinistro_re.config.settings import get_settings
from sinistro_re.domain.tool_result import ToolResult
from sinistro_re.tools.common import PROJECT_ROOT, correlation_id_from


async def get_customer_profile(
    customer_id: str, tool_context: ToolContext
) -> dict[str, object]:
    """Obtém apenas atributos sintéticos necessários ao fluxo."""
    started = perf_counter()
    settings = get_settings()
    if settings.tool_mode != "mock":
        raise NotImplementedError("Integração real de perfil não habilitada")
    path = PROJECT_ROOT / "tests" / "fixtures" / "customer" / "customer_profiles.json"
    profiles: list[dict[str, object]] = json.loads(path.read_text(encoding="utf-8"))
    profile = next((item for item in profiles if item["customer_id"] == customer_id), None)
    result = ToolResult(
        ok=profile is not None,
        code="OK" if profile else "PROFILE_NOT_FOUND",
        data=profile or {},
        source="mock",
        mock=True,
        latency_ms=round((perf_counter() - started) * 1000),
        correlation_id=correlation_id_from(tool_context),
    )
    return result.model_dump()
