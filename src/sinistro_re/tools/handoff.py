"""Payload de transbordo sem efeito colateral."""

from typing import Any

from sinistro_re.domain.tool_result import ToolResult


def create_handoff_package(
    summary: str,
    classification: dict[str, Any],
    evidence_ids: list[str],
    questions_and_answers: list[dict[str, str]],
    missing_fields: list[str],
    reason: str,
) -> dict[str, object]:
    """Gera pacote local para o operador; não envia nem grava aviso."""
    return ToolResult(
        ok=True,
        code="OK",
        data={
            "summary": summary,
            "classification": classification,
            "evidence_ids": evidence_ids,
            "questions_and_answers": questions_and_answers,
            "missing_fields": missing_fields,
            "reason": reason,
        },
        source="local",
        mock=True,
    ).model_dump()

