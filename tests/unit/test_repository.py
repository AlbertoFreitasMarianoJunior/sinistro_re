"""Testes do retrieval sintético."""

import pytest

from sinistro_re.repositories.mock_coverage_repository import MockCoverageRepository


@pytest.mark.asyncio
async def test_returns_grounded_electrical_damage_match() -> None:
    matches = await MockCoverageRepository().search(
        "A TV queimou depois do retorno de energia", "RE-MOCK", 3
    )

    assert matches[0]["coverage_code"] == "RE-102"
    assert matches[0]["evidence_id"] == "MOCK-RE-102-001"
    assert matches[0]["synthetic"] is True


@pytest.mark.asyncio
async def test_returns_no_match_instead_of_inventing_rule() -> None:
    matches = await MockCoverageRepository().search(
        "O telhado foi atingido por objeto desconhecido", "RE-MOCK", 3
    )

    assert matches == []

