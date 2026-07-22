"""Sanitização determinística para logs estruturados."""

from collections.abc import Mapping
from typing import Any

_SENSITIVE_KEYS = {
    "authorization",
    "token",
    "password",
    "api_key",
    "document",
    "cpf",
    "email",
}


def sanitize_for_log(payload: Mapping[str, Any]) -> dict[str, Any]:
    """Redige chaves sensíveis recursivamente sem alterar o payload original."""
    sanitized: dict[str, Any] = {}
    for key, value in payload.items():
        if key.casefold() in _SENSITIVE_KEYS:
            sanitized[key] = "[REDACTED]"
        elif isinstance(value, Mapping):
            sanitized[key] = sanitize_for_log(value)
        elif isinstance(value, list):
            sanitized[key] = [
                sanitize_for_log(item) if isinstance(item, Mapping) else item for item in value
            ]
        else:
            sanitized[key] = value
    return sanitized

