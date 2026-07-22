"""Utilitários internos para tools."""

from pathlib import Path
from typing import Any

from google.adk.agents import Context as ToolContext

PROJECT_ROOT = Path(__file__).resolve().parents[3]


def correlation_id_from(tool_context: ToolContext) -> str | None:
    """Obtém correlation ID sem assumir que o estado sempre existe."""
    state: Any = getattr(tool_context, "state", None)
    if state is None:
        return None
    try:
        value = state.get("audit:correlation_id") or state.get("correlation_id")
    except AttributeError:
        return None
    return str(value) if value else None
