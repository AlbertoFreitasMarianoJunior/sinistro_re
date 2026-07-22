"""Testes de deny-by-default e segregacão das tools."""

from sinistro_re.agent import root_agent
from sinistro_re.tools.registry import TOOL_ALLOWLIST_BY_AGENT, is_tool_allowed


def test_unknown_agent_is_denied() -> None:
    assert not is_tool_allowed("agente_inventado", "search_coverage_rules")


def test_adk_agents_expose_exact_allowlist() -> None:
    for agent in root_agent.sub_agents:
        actual = {tool.__name__ for tool in agent.tools}
        assert actual == TOOL_ALLOWLIST_BY_AGENT[agent.name]

