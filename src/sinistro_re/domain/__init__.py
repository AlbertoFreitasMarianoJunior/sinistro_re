"""Contratos de domínio do Sinistro RE."""

from sinistro_re.domain.claim import ClaimFacts, ClaimOutcome, ClaimSessionState
from sinistro_re.domain.classification import ClassificationResult
from sinistro_re.domain.dossier import DossierResult
from sinistro_re.domain.eligibility import EligibilityResult
from sinistro_re.domain.tool_result import ToolResult

__all__ = [
    "ClaimFacts",
    "ClaimOutcome",
    "ClaimSessionState",
    "ClassificationResult",
    "DossierResult",
    "EligibilityResult",
    "ToolResult",
]

