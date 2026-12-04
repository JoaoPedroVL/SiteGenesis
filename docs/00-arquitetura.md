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

### ADR-002 — Orquestrador como porta-voz e especialistas como subagentes
- **Data:** 2026-12-04
- **Contexto:** o dono não deve precisar escolher agente nem entender jargão para decidir; além disso, modelos fixados nos prompts envelhecem.
- **Decisão:** só o `orquestrador` é `primary`; os 7 especialistas são `subagent` e herdam o modelo da sessão. O `orquestrador` interpreta o pedido, briefa, revisa e devolve em linguagem simples.
- **Consequências:** uma única porta de entrada; menos decisão para o dono; troca de modelo é global. Para chamar um especialista direto, basta mudar `mode` para `all`.
- **Alternativas rejeitadas:** manter todos como `primary` (o dono teria de escolher) e fixar modelo por agente (envelhece e diverge da sessão).
