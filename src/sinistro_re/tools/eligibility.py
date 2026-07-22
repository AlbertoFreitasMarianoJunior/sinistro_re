"""Elegibilidade Fast Track determinística e mock-first."""

from google.adk.agents import Context as ToolContext

from sinistro_re.domain.eligibility import EligibilityResult


async def check_fast_track_eligibility(
    coverage_code: str | None,
    policy_coverage_codes: list[str],
    evidence_ids: list[str],
    tool_context: ToolContext,
) -> dict[str, object]:
    """Aplica somente a regra sintética FT_RULE_001 usada nos testes."""
    del tool_context
    missing: list[str] = []
    if not coverage_code:
        missing.append("coverage_code")
    if not evidence_ids:
        missing.append("evidence_ids")
    contracted = coverage_code is not None and coverage_code in policy_coverage_codes
    eligible = not missing and contracted
    reasons = ["FT_RULE_001"] if eligible else ["COVERAGE_NOT_CONTRACTED"]
    return EligibilityResult(
        eligible=eligible,
        reason_codes=reasons,
        missing_requirements=missing,
    ).model_dump()
