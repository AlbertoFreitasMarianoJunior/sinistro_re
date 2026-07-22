"""Retrieval lexical determinístico sobre fixtures sintéticas."""

import json
from pathlib import Path
from typing import Any

from sinistro_re.tools.common import PROJECT_ROOT


class MockCoverageRepository:
    """Repositório mock; o score serve apenas para ordenar evidências."""

    def __init__(self, fixture_path: Path | None = None) -> None:
        self.fixture_path = fixture_path or (
            PROJECT_ROOT / "tests" / "fixtures" / "rag" / "coverage_rules.json"
        )

    async def search(
        self, query: str, product_code: str | None, top_k: int
    ) -> list[dict[str, Any]]:
        rules: list[dict[str, Any]] = json.loads(self.fixture_path.read_text(encoding="utf-8"))
        normalized = query.casefold()
        ranked: list[dict[str, Any]] = []
        for rule in rules:
            if product_code and rule["product_code"] != product_code:
                continue
            hits = sum(keyword.casefold() in normalized for keyword in rule["keywords"])
            if hits == 0:
                continue
            match = dict(rule)
            match["score"] = round(min(0.99, 0.70 + 0.08 * hits), 2)
            ranked.append(match)
        ranked.sort(key=lambda item: float(item["score"]), reverse=True)
        return ranked[:top_k]

