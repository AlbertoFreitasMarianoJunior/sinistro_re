"""Valida configuração sem iniciar o servidor ADK."""

from sinistro_re.config import get_settings, validate_production_config


def main() -> None:
    settings = get_settings()
    if settings.environment == "prod":
        validate_production_config(settings)
    print(f"Configuração válida para environment={settings.environment}")


if __name__ == "__main__":
    main()

