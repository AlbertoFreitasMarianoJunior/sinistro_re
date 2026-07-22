"""Bloqueios de configuração produtiva."""

import pytest
from pydantic import ValidationError

from sinistro_re.config.settings import Settings


def test_production_cannot_enable_long_term_memory_without_policy() -> None:
    with pytest.raises(ValidationError, match="Memória longa"):
        Settings(
            _env_file=None,
            environment="prod",
            tool_mode="real",
            long_term_memory_enabled=True,
        )


def test_valid_real_production_requires_cloud_coordinates() -> None:
    with pytest.raises(ValidationError, match="Projeto e localização"):
        Settings(
            _env_file=None,
            environment="prod",
            tool_mode="real",
            google_cloud_project="",
            google_cloud_location="",
        )
