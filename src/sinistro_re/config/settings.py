"""Configuração tipada e validações de segurança do runtime."""

from functools import lru_cache
from typing import Annotated, Literal

from pydantic import Field, field_validator, model_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict

SUPPORTED_GENERATIVE_MODELS = frozenset({"gemini-2.5-flash", "gemini-3.5-flash"})


class Settings(BaseSettings):
    """Configuração carregada do ambiente, com defaults seguros para desenvolvimento."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    app_name: str = "sinistro-re-agent"
    environment: Literal["local", "dev", "hml", "prod"] = "local"
    google_cloud_project: str | None = None
    google_cloud_location: str | None = None
    google_genai_use_enterprise: bool = True

    tool_mode: Literal["mock", "real"] = "mock"
    tool_timeout_seconds: int = Field(default=5, ge=1, le=60)
    tool_max_retries: int = Field(default=2, ge=0, le=5)
    supported_generative_models: Annotated[frozenset[str], NoDecode] = Field(
        default=SUPPORTED_GENERATIVE_MODELS
    )
    model_fast: str = "gemini-2.5-flash"
    model_reasoning: str = "gemini-3.5-flash"
    model_dossier: str = "gemini-2.5-flash"
    model_lifecycle_validation_enabled: bool = True
    embedding_model: str = "gemini-embedding-001"

    max_investigation_turns: int = Field(default=8, ge=1, le=20)
    classification_confidence_threshold: float = Field(default=0.80, ge=0, le=1)
    long_term_memory_enabled: bool = False
    a2a_enabled: bool = False
    mcp_enabled: bool = False
    otel_enabled: bool = True
    cloud_trace_enabled: bool = False
    allow_public_access: bool = False

    @field_validator("supported_generative_models", mode="before")
    @classmethod
    def parse_model_catalog(cls, value: object) -> object:
        """Aceita o catálogo como CSV em variáveis de ambiente."""
        if isinstance(value, str):
            return frozenset(item.strip() for item in value.split(",") if item.strip())
        return value

    @model_validator(mode="after")
    def validate_policy(self) -> "Settings":
        """Impede modelos não aprovados e configurações inseguras."""
        if not SUPPORTED_GENERATIVE_MODELS.issubset(self.supported_generative_models):
            raise ValueError("O catálogo deve incluir todos os modelos obrigatórios da spec")

        configured_models = {self.model_fast, self.model_reasoning, self.model_dossier}
        unsupported = configured_models - self.supported_generative_models
        if unsupported:
            raise ValueError(f"Modelos fora da allowlist: {sorted(unsupported)}")

        if self.allow_public_access:
            raise ValueError("ALLOW_PUBLIC_ACCESS deve permanecer false")

        if self.environment == "prod":
            if self.tool_mode == "mock":
                raise ValueError("TOOL_MODE=mock é proibido em produção")
            if self.long_term_memory_enabled:
                raise ValueError("Memória longa em produção exige ADR e policy aprovadas")
            if not self.google_genai_use_enterprise:
                raise ValueError("Produção deve usar Gemini Enterprise/Vertex AI")
            if not self.google_cloud_project or not self.google_cloud_location:
                raise ValueError("Projeto e localização Google Cloud são obrigatórios em produção")

        return self


@lru_cache
def get_settings() -> Settings:
    """Retorna uma instância imutável por processo da configuração validada."""
    return Settings()


def validate_production_config(settings: Settings | None = None) -> None:
    """Valida explicitamente uma configuração destinada à produção."""
    candidate = settings or get_settings()
    if candidate.environment != "prod":
        raise ValueError("ENVIRONMENT deve ser prod para esta validação")
