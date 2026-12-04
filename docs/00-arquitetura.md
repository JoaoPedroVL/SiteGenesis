# 00 — Arquitetura (Agente Orquestrador)

> Preenchido pelo agente `orquestrador`. Pendente: Fase 0.

## Fases e critérios de aceite

_pendente_

## ADRs

### ADR-001 — Contrato único de agentes, agnóstico de projeto
- **Data:** 2026-12-04
- **Contexto:** os prompts estavam amarrados a um domínio e a uma stack específicos (prefeituras, PostgreSQL, `services/api`, `apps/web`), com referências a arquivos inexistentes. O time quebrava em qualquer projeto diferente.
- **Decisão:** regras comuns em `.opencode/AGENT_CONTRACT.md`; prompts curtos com descoberta obrigatória de contexto e stack; nenhuma tecnologia presumida; stack, mapa de documentos e time registrados no `PROJECT_CONTEXT.md`.
- **Consequências:** o time serve a qualquer projeto; exige `PROJECT_CONTEXT.md` preenchido; prompts não citam mais caminhos específicos de uma stack.
- **Alternativas rejeitadas:** manter um conjunto de prompts por projeto (duplicação e deriva entre cópias).
