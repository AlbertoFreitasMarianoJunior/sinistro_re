"""Contrato de retrieval sem geração."""

from typing import Any, Protocol


class CoverageRepository(Protocol):
    """Busca regras versionadas e com provenance."""

    async def search(
        self, query: str, product_code: str | None, top_k: int
    ) -> list[dict[str, Any]]: ...

