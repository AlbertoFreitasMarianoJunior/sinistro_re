"""Nodes determinísticos do grafo ADK."""

from uuid import uuid4

from google.adk.agents import Context

from sinistro_re.tools.required_fields import ELECTRICAL_DAMAGE_REQUIRED_FIELDS


def initialize_context(ctx: Context) -> str:
    """Inicializa chaves mínimas e correlation ID."""
    ctx.state.setdefault("correlation_id", str(uuid4()))
    ctx.state.setdefault("facts", {})
    ctx.state.setdefault("investigation_turns", 0)
    return "initialized"


def normalize_input(ctx: Context) -> str:
    """Normaliza apenas espaços do relato; não altera semântica."""
    report = str(ctx.state.get("original_report", ""))
    ctx.state["original_report"] = " ".join(report.split())
    return "normalized"


def check_completeness(ctx: Context) -> str:
    """Calcula campos ausentes e retorna a rota do grafo."""
    facts = dict(ctx.state.get("facts", {}))
    missing = [field for field in ELECTRICAL_DAMAGE_REQUIRED_FIELDS if facts.get(field) is None]
    ctx.state["missing_fields"] = missing
    return "incomplete" if missing else "complete"


def ask_customer(ctx: Context) -> str:
    """Marca interrupção conversacional para coletar o próximo fato."""
    ctx.state["routing_destination"] = "customer"
    return "await_customer"


def retrieve_context(ctx: Context) -> str:
    """Marca o gate de retrieval; tools fazem a consulta efetiva."""
    ctx.state["workflow_stage"] = "retrieve_context"
    return "ready"


def confidence_gate(ctx: Context) -> str:
    """Roteia baixa confiança para humano."""
    confidence = float(ctx.state.get("classification_confidence") or 0)
    threshold = float(ctx.state.get("classification_confidence_threshold") or 0.8)
    return "low" if confidence < threshold else "ok"


def eligibility_node(ctx: Context) -> str:
    """Marca execução da elegibilidade determinística."""
    return "eligible" if ctx.state.get("fast_track_eligible") else "not_eligible"


def dossier_node(ctx: Context) -> str:
    """Confirma que o dossiê foi produzido antes do roteamento."""
    return "ready" if ctx.state.get("dossier") else "missing"


def outcome_router(ctx: Context) -> str:
    """Define destino final sem delegar a decisão ao LLM."""
    destination = "fast_track" if ctx.state.get("fast_track_eligible") else "human_handoff"
    ctx.state["routing_destination"] = destination
    return destination


def human_handoff(ctx: Context) -> str:
    """Marca transbordo seguro."""
    ctx.state["human_handoff_required"] = True
    ctx.state["routing_destination"] = "human_handoff"
    return "done"


def fast_track(ctx: Context) -> str:
    """Marca somente o roteamento sintético, sem pagamento ou aprovação."""
    ctx.state["human_handoff_required"] = False
    ctx.state["routing_destination"] = "fast_track"
    return "done"

