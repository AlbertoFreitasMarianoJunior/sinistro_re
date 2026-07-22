# Agente Inteligente de Sinistro RE

Bootstrap da Fase 1 da `SPEC_SINISTRO_RE_ADK.md`, implementado com Google ADK 2.5.0.

## Desenvolvimento local

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
Copy-Item .env.example .env
.\.venv\Scripts\adk.exe web src
```

O ADK Web deve ser usado somente em desenvolvimento e com bind local. Autenticação Google local
deve usar Application Default Credentials (ADC); credenciais nunca devem ser adicionadas ao repo.

Antes da primeira chamada ao modelo, informe `GOOGLE_CLOUD_PROJECT` no `.env`, habilite a API
Vertex AI no projeto e autentique o ambiente local com o Google Cloud CLI:

```powershell
gcloud auth application-default login
gcloud config set project SEU_PROJECT_ID
```

O projeto usa `GOOGLE_GENAI_USE_ENTERPRISE=true`, conforme a API do `google-genai` fixado. Não é
necessário nem permitido salvar uma API key no repositório.

## Qualidade

```powershell
.\.venv\Scripts\ruff.exe check .
.\.venv\Scripts\mypy.exe
.\.venv\Scripts\pytest.exe
.\.venv\Scripts\python.exe scripts\verify_no_public_access.py
```

O pacote inclui agentes especializados, tools mock-first, workflow ADK em grafo, gates
determinísticos, fixtures sintéticas e o eval set `tests/evals/sinistro_re_mvp.evalset.json`.
O eval comportamental chama o Gemini e deve ser executado na máquina autenticada:

```powershell
.\.venv\Scripts\adk.exe eval src\sinistro_re\__init__.py tests\evals\sinistro_re_mvp.evalset.json --print_detailed_results
```

As integrações reais de apólice, perfil e RAG continuam intencionalmente desabilitadas até que
existam endpoints e contratos corporativos aprovados.
