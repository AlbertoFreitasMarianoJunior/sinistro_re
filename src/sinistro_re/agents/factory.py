"""Fábricas dos agentes ADK com responsabilidade única."""

from pathlib import Path

from google.adk.agents import Agent

from sinistro_re.agents.schemas import InvestigationResult
from sinistro_re.config.settings import Settings
from sinistro_re.domain.classification import ClassificationResult
from sinistro_re.domain.dossier import DossierResult
from sinistro_re.tools.coverage_rules import search_coverage_rules
from sinistro_re.tools.customer_profile import get_customer_profile
from sinistro_re.tools.policy_context import get_policy_context
from sinistro_re.tools.required_fields import get_required_claim_fields

PROMPTS_DIR = Path(__file__).resolve().parents[1] / "prompts"


def _prompt(name: str) -> str:
    return (PROMPTS_DIR / name).read_text(encoding="utf-8")


def build_investigator_agent(settings: Settings) -> Agent:
    """Cria investigador limitado à tool de campos requeridos."""
    return Agent(
        name="investigador_agent",
        description="Coleta um fato faltante por vez sem classificar cobertura.",
        model=settings.model_fast,
        instruction=_prompt("investigator.md"),
        tools=[get_required_claim_fields],
        output_schema=InvestigationResult,
        output_key="temp:investigation_result",
    )


def build_classifier_agent(settings: Settings) -> Agent:
    """Cria classificador limitado às fontes de evidência e apólice."""
    return Agent(
        name="classificador_agent",
        description="Classifica somente com regras recuperadas e contexto de apólice.",
        model=settings.model_reasoning,
        instruction=_prompt("classifier.md"),
        tools=[search_coverage_rules, get_customer_profile, get_policy_context],
        output_schema=ClassificationResult,
        output_key="classification",
    )


def build_dossier_agent(settings: Settings) -> Agent:
    """Cria sintetizador sem acesso a tools."""
    return Agent(
        name="dossie_agent",
        description="Produz um resumo fiel de 3 a 4 linhas para o operador.",
        model=settings.model_dossier,
        instruction=_prompt("dossier.md"),
        tools=[],
        output_schema=DossierResult,
        output_key="dossier",
    )

