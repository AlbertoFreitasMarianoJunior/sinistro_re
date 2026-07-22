# AGENTS.md — Regras do Codex para Sinistro RE

Este repositório implementa o **Agente Inteligente de Sinistro RE**.

## Fonte de verdade

Leia obrigatoriamente `SPEC_SINISTRO_RE_ADK.md` antes de editar qualquer código.

## Restrições invioláveis

- Framework agêntico obrigatório: **Google Agent Development Kit (ADK)**.
- Não usar LangChain, LangGraph, CrewAI, AutoGen ou framework substituto.
- Python + ADK 2.x.
- Verifique a API da versão instalada antes de escrever chamadas ADK.
- Não invente classes, parâmetros ou métodos.
- Modelos Gemini configuráveis; nunca espalhar model IDs pelo código.
- O catálogo deve suportar explicitamente `gemini-2.5-flash` e `gemini-3.5-flash`; não remover `gemini-2.5-flash` sem alteração aprovada da spec.
- Troca de modelo exige validação de lifecycle e regressão via ADK Eval.
- Produção é privada por padrão.
- `ALLOW_PUBLIC_ACCESS=false`.
- Nunca criar `allUsers`.
- Nunca habilitar `allow-unauthenticated`.
- Sem secrets no repositório.
- ADC no desenvolvimento local.
- Preferir Agent Identity/IAM no runtime.
- Tools são allowlisted por agente.
- Integrações sem endpoint real devem usar mock.
- Não inventar endpoint da Porto.
- Não inventar regra de cobertura.
- Código de cobertura só pode vir de fonte/tool.
- Guardrails e logging são determinísticos; não criar guardrail/logger agent.
- ADK Web é apenas desenvolvimento.
- A2A remoto usa Agent Registry; sem URL hard-coded.
- MCP somente governado e allowlisted.

## Modo de trabalho

Para cada alteração:

1. informe a fase da spec;
2. inspecione o código existente;
3. confira a versão de `google-adk`;
4. planeje a menor alteração útil;
5. implemente;
6. rode os testes afetados;
7. rode ADK eval se mudou comportamento;
8. reporte pendências reais.

Não masque teste vermelho. Não implemente TODO real com payload imaginário.

## Definition of Done

A alteração deve:

- usar ADK;
- estar tipada;
- possuir teste;
- ter observabilidade quando aplicável;
- preservar private-by-default;
- não ampliar IAM silenciosamente;
- manter mock e real sob o mesmo contrato.
