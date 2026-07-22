"""Garante que o eval set segue o schema real do ADK fixado."""

from pathlib import Path

from google.adk.evaluation.eval_set import EvalSet


def test_eval_set_is_valid_for_installed_adk() -> None:
    path = Path("tests/evals/sinistro_re_mvp.evalset.json")
    eval_set = EvalSet.model_validate_json(path.read_text(encoding="utf-8"))

    assert len(eval_set.eval_cases) == 15

