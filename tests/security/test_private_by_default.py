"""Regressões de segurança do bootstrap."""

import pytest
from pydantic import ValidationError

from sinistro_re.config.settings import Settings


def test_public_access_is_always_rejected() -> None:
    with pytest.raises(ValidationError, match="deve permanecer false"):
        Settings(_env_file=None, allow_public_access=True)

