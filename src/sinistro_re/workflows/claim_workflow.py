"""Grafo ADK 2.5 do fluxo crítico de Sinistro RE."""

from google.adk.workflow import START, Workflow, node

from sinistro_re.workflows import nodes

initialize_context = node(nodes.initialize_context)
normalize_input = node(nodes.normalize_input)
check_completeness = node(nodes.check_completeness)
ask_customer = node(nodes.ask_customer)
retrieve_context = node(nodes.retrieve_context)
confidence_gate = node(nodes.confidence_gate)
eligibility_node = node(nodes.eligibility_node)
dossier_node = node(nodes.dossier_node)
outcome_router = node(nodes.outcome_router)
human_handoff = node(nodes.human_handoff)
fast_track = node(nodes.fast_track)

claim_workflow = Workflow(
    name="claim_workflow",
    description="Controla gates e roteamento do sinistro sem decisão probabilística.",
    edges=[
        (START, initialize_context),
        (initialize_context, normalize_input),
        (normalize_input, check_completeness),
        (check_completeness, {"incomplete": ask_customer, "complete": retrieve_context}),
        (retrieve_context, confidence_gate),
        (confidence_gate, {"low": human_handoff, "ok": eligibility_node}),
        (eligibility_node, dossier_node),
        (dossier_node, outcome_router),
        (outcome_router, {"fast_track": fast_track, "human_handoff": human_handoff}),
    ],
)

