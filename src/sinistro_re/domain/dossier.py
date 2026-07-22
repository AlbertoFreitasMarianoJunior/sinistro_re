"""Saída estruturada do gerador de dossiê."""

from pydantic import BaseModel


class DossierResult(BaseModel):
    """Resumos fiéis para cliente e operador."""

    dossier_text: str
    customer_summary: str
    operator_summary: str

