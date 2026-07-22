"""Testes da configuração centralizada."""

import pytest
from pydantic import ValidationError

from sinistro_re.config.settings import SUPPORTED_GENERATIVE_MODELS, Settings


def test_defaults_are_private_and_mock_first() -> None:
    settings = Settings(_env_file=None)

    assert settings.allow_public_access is False
    assert settings.tool_mode == "mock"
    assert settings.google_genai_use_enterprise is True
    assert settings.long_term_memory_enabled is False
    assert settings.supported_generative_models >= SUPPORTED_GENERATIVE_MODELS


def test_rejects_model_outside_allowlist() -> None:
    with pytest.raises(ValidationError, match="Modelos fora da allowlist"):
        Settings(_env_file=None, model_fast="modelo-arbitrario")


def test_rejects_mock_in_production() -> None:
    with pytest.raises(ValidationError, match="proibido em produção"):
        Settings(_env_file=None, environment="prod", tool_mode="mock")


def test_parses_model_catalog_from_csv_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv(
        "SUPPORTED_GENERATIVE_MODELS",
        "gemini-2.5-flash,gemini-3.5-flash",
    )

    settings = Settings(_env_file=None)

    assert settings.supported_generative_models == SUPPORTED_GENERATIVE_MODELS
