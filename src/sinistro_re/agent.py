"""Ponto de entrada convencional do Google ADK CLI."""

from sinistro_re.agents.coordinator import build_root_agent
from sinistro_re.config.settings import get_settings

root_agent = build_root_agent(get_settings())

