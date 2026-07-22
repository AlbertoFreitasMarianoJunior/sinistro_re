"""Esqueleto desabilitado da integração real Vertex Vector Search."""

from typing import Any


class VertexVectorCoverageRepository:
    """Integração futura condicionada a índice e contratos aprovados."""

    async def search(
        self, query: str, product_code: str | None, top_k: int
    ) -> list[dict[str, Any]]:
        raise NotImplementedError("RAG Vertex Vector real não habilitado")

