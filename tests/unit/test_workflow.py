"""Validação estrutural do grafo ADK 2.5."""

from sinistro_re.workflows import claim_workflow


def test_claim_workflow_contains_critical_gates() -> None:
    assert claim_workflow.graph is not None
    names = {node.name for node in claim_workflow.graph.nodes}

    assert {
        "initialize_context",
        "normalize_input",
        "check_completeness",
        "retrieve_context",
        "confidence_gate",
        "eligibility_node",
        "dossier_node",
        "outcome_router",
        "human_handoff",
        "fast_track",
    } <= names

