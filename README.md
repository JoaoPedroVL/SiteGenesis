# SiteGenesis

Plataforma de dados do Ecossistema Rio Doce — Gênesis 2026. Reúne o diagnóstico
documental dos seis municípios da Microrregião de Planejamento Rio Doce (ES) e os
instrumentos de pesquisa de campo.

## O que tem no repositório

| Pasta | Conteúdo |
|---|---|
| `site/` | Protótipo do site de dados (arquivo único, sem back-end) |
| `questionario/` | App dos 4 instrumentos de coleta + exportação CSV/codebook |
| `docs/` | Produto, relatório extraído, questionário original e plano de atualização |
| `.opencode/` | Time de agentes que opera o projeto |

Para abrir o protótipo: `site/index.html` no navegador, ou `python3 -m http.server`
na raiz e acessar `http://localhost:8000/site/`.

## Time de agentes

Operado por um time de 8 agentes do OpenCode (1 orquestrador + 7 especialistas).

## Como usar

1. Abra o OpenCode nesta pasta. Os agentes são descobertos sozinhos de `.opencode/agents/`.
2. Escolha o agente na TUI (`Tab`/seletor de agente) ou rode via CLI:
   ```bash
   opencode run --agent orquestrador "Monte o plano do MVP"
   opencode run --agent produto "Analise as respostas do questionário"
   ```
3. O orquestrador pode chamar os especialistas como subagentes:
   ```text
   Use o subagente produto para definir personas e backlog do MVP.
   ```
4. Atalhos:
   - `/descoberta` — inicia a Fase 0 com o Agente de Produto
   - `/handoff <objetivo>` — passagem padronizada entre agentes
   - `/checar-modelos` — revalida quais modelos gratuitos respondem
5. **Sempre** que um agente devolver "DECISÕES PARA O CONTEXTO", cole em
   `PROJECT_CONTEXT.md`. É a única memória compartilhada.

## Estrutura

```
PROJECT_CONTEXT.md            # memória compartilhada (fonte de verdade)
README.md                     # este guia
.opencode/agents/             # os 8 agentes
  orquestrador.md   produto.md    coleta.md     dados.md
  backend.md        frontend.md   juridico.md   qa.md
.opencode/commands/           # /descoberta, /handoff, /checar-modelos
docs/
  00-arquitetura.md           # Agente 0
  01-produto.md               # Agente 1
  02-fontes.md                # Agente 2
  03-modelo-dados.md          # Agente 3
  04-api.md                   # Agente 4
  05-frontend.md              # Agente 5
  06-juridico.md              # Agente 6
  07-qa-devops.md             # Agente 7
  modelos-testados.md         # modelos gratuitos validados
scripts/check-modelos.sh      # teste de liveness dos modelos
```

Convenções de código (criadas pelos agentes quando chegarem lá):
`connectors/<prefeitura>/`, `db/migrations/`, `services/api/`, `apps/web/`, `infra/`, `tests/`.

## Modelos (validados por chamada real em 2026-12-03)

| Agente | Modelo | Fallback |
|---|---|---|
| orquestrador | `nvidia/moonshotai/kimi-k3.1-pro` | `nvidia/nvidia/nemotron-3-ultra-550b-a55b` |
| produto | `nvidia/mistralai/mistral-large-4-1t-a52b` | `nvidia/moonshotai/kimi-k3.1-pro` |
| coleta | `nvidia/stepfun-ai/step-5-preview` | `opencode/deepseek-v4.1-flash-free` |
| dados | `nvidia/nvidia/nemotron-3-ultra-550b-a55b` | `nvidia/mistralai/mistral-large-4-1t-a52b` |
| backend | `nvidia/stepfun-ai/step-5-preview` | `opencode/deepseek-v4.1-flash-free` |
| frontend | `nvidia/z-ai/glm-5.3-flash` | `nvidia/minimaxai/minimax-m3.1-flash` |
| juridico | `nvidia/mistralai/mistral-large-4-1t-a52b` | `nvidia/moonshotai/kimi-k3.1-pro` |
| qa | `opencode/deepseek-v4.1-flash-free` | `nvidia/z-ai/glm-5.3-flash` |

Para trocar o modelo de um agente, edite o campo `model:` no frontmatter do arquivo em
`.opencode/agents/`. Se um modelo gratuito bater rate limit, use o fallback.

## Fluxo

```text
Fase 0: Descoberta        produto  ->  orquestrador (MVP + arquitetura)
Fase 1: Fundações         coleta  <->  dados   (juridico revisa dados pessoais)
Fase 2: Produto           backend (contrato OpenAPI)  ->  frontend
Fase 3: Qualidade         qa  ->  deploy, monitoramento, runbook
Final:                    orquestrador revisa e atualiza backlog
```

**Regra de ouro:** 1 prefeitura e 1 tipo de dado no ciclo completo
(coleta → banco → API → tela → deploy) antes de replicar.

## Permissões

- **orquestrador, produto, juridico:** leitura livre, escrita só em `docs/` e
  `PROJECT_CONTEXT.md`; sem shell.
- **dados:** shell pede confirmação.
- **coleta, backend, frontend, qa:** acesso completo de edição e shell.

## Próximo passo

Rodar `/descoberta` (ou preencher as respostas do questionário em
`PROJECT_CONTEXT.md`) e seguir para o orquestrador.
