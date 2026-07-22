"""Tool RAG mock-first para regras de cobertura."""

from time import perf_counter

from google.adk.agents import Context as ToolContext

from sinistro_re.config.settings import get_settings
from sinistro_re.domain.tool_result import ToolResult
from sinistro_re.repositories.firestore_coverage_repository import (
    FirestoreCoverageRepository,
)
from sinistro_re.repositories.mock_coverage_repository import MockCoverageRepository
from sinistro_re.tools.common import correlation_id_from


async def search_coverage_rules(
    query: str,
    product_code: str | None,
    top_k: int,
    tool_context: ToolContext,
) -> dict[str, object]:
    """Busca regras sintéticas com evidence ID; não decide cobertura."""
    started = perf_counter()
    settings = get_settings()
    repository = (
        MockCoverageRepository()
        if settings.tool_mode == "mock"
        else FirestoreCoverageRepository()
    )
    matches = await repository.search(query=query, product_code=product_code, top_k=top_k)
    result = ToolResult(
        ok=bool(matches),
        code="OK" if matches else "RAG_NO_MATCH",
        message=None if matches else "Nenhuma regra aplicável foi encontrada.",
        data={"matches": matches},
        source="mock" if settings.tool_mode == "mock" else "firestore",
        mock=settings.tool_mode == "mock",
        latency_ms=round((perf_counter() - started) * 1000),
        correlation_id=correlation_id_from(tool_context),
    )
    return result.model_dump()
