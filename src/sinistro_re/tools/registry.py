"""Allowlist explícita de tools por agente."""

TOOL_ALLOWLIST_BY_AGENT: dict[str, frozenset[str]] = {
    "investigador_agent": frozenset({"get_required_claim_fields"}),
    "classificador_agent": frozenset(
        {"search_coverage_rules", "get_customer_profile", "get_policy_context"}
    ),
    "eligibility_node": frozenset({"check_fast_track_eligibility"}),
    "dossie_agent": frozenset(),
}


def is_tool_allowed(agent_name: str, tool_name: str) -> bool:
    """Aplica deny-by-default a uma chamada de tool."""
    return tool_name in TOOL_ALLOWLIST_BY_AGENT.get(agent_name, frozenset())

