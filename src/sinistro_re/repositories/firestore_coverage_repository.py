"""Esqueleto desabilitado da integração real Firestore."""

from typing import Any


class FirestoreCoverageRepository:
    """Integração futura; nenhum endpoint ou contrato é presumido."""

    async def search(
        self, query: str, product_code: str | None, top_k: int
    ) -> list[dict[str, Any]]:
        raise NotImplementedError("RAG Firestore real não habilitado")

