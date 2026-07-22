"""Verifica indicadores proibidos de exposição pública no repositório."""

from pathlib import Path

FORBIDDEN = ("all" + "Users", "allow-" + "unauthenticated")
SCANNED_SUFFIXES = {".py", ".tf", ".yaml", ".yml", ".json", ".ps1", ".sh"}


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    violations: list[str] = []
    for path in root.rglob("*"):
        if ".venv" in path.parts or not path.is_file() or path.suffix not in SCANNED_SUFFIXES:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        if any(marker in text for marker in FORBIDDEN):
            violations.append(str(path.relative_to(root)))
    if violations:
        raise SystemExit(f"Configuração pública detectada em: {violations}")
    print("Nenhum indicador de acesso público detectado.")


if __name__ == "__main__":
    main()
