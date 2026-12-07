# PROJECT_CONTEXT

> Memória compartilhada do time de agentes. **Se não está aqui, os outros agentes não sabem.**
> Toda resposta de agente termina com "DECISÕES PARA O CONTEXTO" — cole aqui.
> Última atualização: 2026-12-04

## Stack e convenções (todo agente confirma antes de agir)
- **Tipo:** site estático (HTML/CSS/JS em arquivo único) + app de questionário com servidor local em Python stdlib.
- **Hospedagem:** GitHub Pages, deploy por `.github/workflows/pages.yml`; build em `scripts/build-pages.sh`.
- **Persistência:** não há banco. Dados secundários ficam embutidos no HTML; dados primários são consolidados externamente (R/SPSS) e publicados como agregado.
- **Idioma:** pt-BR. **Acessibilidade:** WCAG 2.2 AA. **Sem dependências de front-end** (JS puro).
- **Regra:** não introduzir framework, banco ou serviço sem ADR e justificativa de manutenção por uma pessoa.

## Mapa de documentos
| Doc | Conteúdo |
|---|---|
| `PROJECT_CONTEXT.md` | Fonte de verdade: visão, stack, decisões e pendências |
| `docs/00-arquitetura.md` | Arquitetura e ADRs |
| `docs/01-produto.md` | Produto, backlog, rodadas de feedback e MVP |
| `docs/relatorio-2.md` | Fonte dos dados secundários publicados no site |
| `docs/atualizacao-semestral.md` | Ciclo de atualização dos dados |
| `questionario/schema.json` | Instrumentos e perguntas da coleta primária |
| `.opencode/AGENT_CONTRACT.md` | Regras comuns dos agentes e handoff |

## Time de agentes
`orquestrador` é o **porta-voz do dono e única entrada**: ele escolhe o especialista, briefa, revisa e responde em linguagem simples.
Os demais (`produto`, `coleta`, `dados`, `backend`, `frontend`, `juridico`, `qa`) são subagentes e **herdam o modelo da sessão**.
Regras comuns em `.opencode/AGENT_CONTRACT.md`; cada agente só atua na sua área e entrega no doc mapeado acima.

## Visão
- **Objetivo do site:** plataforma de dados do Ecossistema Rio Doce (Genesis 2026) — consolidar e expor dados que hoje ficam "flutuantes"/dispersos entre prefeituras e fontes de fomento [VERIFICADO — Relatório 2]
- **Público-alvo:** prefeituras, ONGs de fomento e demais interessados (cidadãos, jornalistas, pesquisadores) [VERIFICADO — resposta do dono, rodada 1]
- **Problema que resolve:** dados flutuantes (instáveis, dispersos, sem rastreabilidade) sobre o ecossistema [VERIFICADO — resposta do dono]
- **Recorte territorial:** Microrregião de Planejamento Rio Doce/ES — 6 municípios (Aracruz, Ibiraçu, João Neiva, Linhares, Rio Bananal, Sooretama). **Não é a bacia hidrográfica do Rio Doce** [VERIFICADO — Relatório 2, seção 1]
- **Diferencial:** acesso aberto + API fácil [VERIFICADO — resposta do dono, rodada 1]
- **Modelo:** 100% gratuito, sem contas/áreas pagas [VERIFICADO — resposta do dono, rodada 1]

## Escopo
- **MVP (o que entra na v1):** site público com os 6 municípios, abas por tema (população, PIB, empresas, emprego, comparativo, ecossistema, potencial, desafios, fontes) e diagnóstico preliminar aguardando a consolidação primária; questionários A–D para coleta.
- **Fora do escopo (por enquanto):** cadastro/login, backend de produção, cálculo estatístico no site, domínio próprio, API pública.

## Fontes de dados
| Prefeitura | URL/Portal | Formato (API/CSV/HTML/PDF) | Frequência | Status |
|------------|------------|----------------------------|------------|--------|
| _pendente_ | | | | |

## Decisões técnicas (ADRs resumidos)
| Data | Decisão | Motivo | Agente |
|------|---------|--------|--------|
| 2026-12-03 | Time de 8 agentes criado em `.opencode/agents/` | Padronizar o fluxo e a memória compartilhada | Orquestrador |
| 2026-12-03 | Modelos gratuitos vivos validados por chamada real (ver `docs/modelos-testados.md`) | Evitar modelos mortos/instáveis | Orquestrador |
| 2026-12-03 | Questionário web (HTML único, escala fixa 1–6, exporta CSV com BOM p/ SPSS/R) embutido em `docs/01-produto.md` → destino: `questionario/index.html` | Dono pediu formulário web exportável em CSV numérico 1–6 | Produto |
| 2026-12-03 | Contrato do CSV do questionário: colunas `respondente, data_hora, Q01..Q16` (inteiros 1–6) | Compatibilidade com SPSS/R | Produto |
| 2026-12-04 | App do questionário em `questionario/` (index.html + server.py Python stdlib) e validado pelo QA: 200/201/422 e CSV com BOM | Dono pediu front + back para exportar CSV | Produto + QA |
| 2026-12-04 | Questionário refeito com base no instrumento real (4 instrumentos A/B/C/D, 64 perguntas de `docs/questionario-original.md`); app em `questionario/` com `schema.json` | Versão anterior era genérica e não seguia o Questionário Institucional | Produto |
| 2026-12-04 | Escalas originais preservadas (Likert 5, Likert 7 com 6=NS/7=NA) + `codebook.csv` (376 variáveis); CSV wide com 221 colunas e dummies para múltipla escolha | Integridade para SPSS/R; não forçar 1–6 | Produto + QA |
| 2026-12-04 | Protótipo do site criado em `site/index.html`: arquivo único, dados embutidos em JS, dropdown de 6 municípios + microrregião e 10 abas | Dono pediu primeiro site para avaliar aparência e conteúdo | Produto |
| 2026-12-04 | Fonte única do protótipo: `docs/relatorio-2.md`; toda tela exibe fonte e ressalva metodológica | Não inventar número; o relatório é diagnóstico preliminar | Produto |
| 2026-12-04 | Protótipo validado com Playwright/Chromium: 7 regiões × 10 abas, sem erro de console ou painel vazio; responsivo até 390 px | Garantir que a avaliação do dono não trave por bug de render | Produto + QA |
| 2026-12-04 | Lista de atores restrita a organizações/programas citados nominalmente no Relatório 2; Rio Bananal exibe lacuna explícita | Feedback do dono: não listar o que não está no documento | Produto |
| 2026-12-04 | Aba "Comparativo" com barras (população, PIB, CNPJ, RAIS), posição 1º–6º e destaque da região nas tabelas | Feedback do dono: mostrar dados comparativos | Produto |
| 2026-12-04 | Ciclo de atualização semestral especificado em `docs/atualizacao-semestral.md` (bots + diff + aprovação humana + rollback) | Próxima fase após aprovação do conteúdo | Produto |
| 2026-12-04 | Questionários definidos como **fonte primária**; dados oficiais (IBGE/PIB/CNPJ/RAIS/atores) como secundários | Alinhamento do dono com a direção | Dono + Produto |
| 2026-12-04 | Nova aba "Diagnóstico preliminar" cruza primário × secundário, com matriz, status da coleta e 6 indicadores (sem valor até haver respostas válidas) | Pedido do dono; não inventar dado primário | Produto |
| 2026-12-04 | Regras do cruzamento: n por município, NS/NA separados, divergência é achado, sem causalidade | Rigor metodológico do estudo | Produto |
| 2026-12-04 | Aba "Diagnóstico preliminar" reposicionada como última aba | Pedido do dono | Produto |
| 2026-12-04 | Dados primários serão consolidados externamente em R/SPSS pelo professor; o site publica o agregado, não calcula das respostas brutas | Definição do dono/direção | Dono + Produto |
| 2026-12-04 | Cruzamentos do diagnóstico ficam em aberto (matriz é referência, ajustável) | Pedido do dono | Produto |
| 2026-12-04 | GitHub Pages habilitado (build_type=workflow) e deploy automático via `.github/workflows/pages.yml` | Prévia de teste sem domínio | Produto |
| 2026-12-04 | Prévia: joaopedrovl.github.io/SiteGenesis/ (landing), /site/ (dados) e /questionario/ (modo demonstração) | Validar com os membros | Produto |
| 2026-12-04 | Questionário no Pages não grava em servidor: modo demonstração salva em localStorage e permite baixar JSON | Pages é estático; backend Python não roda lá | Produto |
| 2026-12-04 | Time de agentes reescrito como agnóstico de projeto: contrato único em `.opencode/AGENT_CONTRACT.md` + descoberta obrigatória de stack | Prompts antigos quebravam fora do domínio de prefeituras | Produto + Orquestrador |
| 2026-12-04 | Stack, mapa de documentos e time registrados no topo do `PROJECT_CONTEXT.md`; escopo do MVP atualizado | Dar contexto a qualquer agente em projeto novo | Produto |
| 2026-12-04 | Mantidos os 8 agentes; o `orquestrador` vira porta-voz do dono e única entrada | Dono disse o que quer; ele orienta o melhor agente | Dono + Produto |
| 2026-12-04 | Especialistas passam a `subagent` e herdam o modelo da sessão (sem `model` fixo) | Troca de modelo global e uma só porta de entrada | Dono + Produto |
| 2026-12-04 | `juridico` só edita o próprio doc e o contexto; mudanças em outras áreas são explicadas ao dono sem jargão | Dono quer clareza e controle do que muda | Dono + Produto |
| 2026-12-07 | Identidade visual do site de dados alinhada à do site oficial (https://www.genesisriodoce.com.br/): azul #006de0, azul-escuro #082b61, turquesa #00d4d7, fonte Inter, cartões claros, logo oficial em SVG local | Padronizar a marca entre site oficial e diagnóstico | Dono + Frontend |

## Stack
- **Backend:** _a definir (sugestão do Agente 4: Python + FastAPI)_
- **Banco:** _a definir (sugestão do Agente 3: PostgreSQL)_
- **Frontend:** _a definir_
- **Hospedagem:** _a definir_
- **Filas/Agendador:** _a definir_

## Modelo de dados (resumo)
_pendente — Agente 3_

## Riscos e pendências
| Risco | Nível | Mitigação | Status |
|-------|-------|-----------|--------|
| Prefeituras mudarem o layout dos portais | alto | Conectores versionados + alerta de quebra | pendente |
| Dados pessoais (servidores/folha) | alto | Revisão do Agente 6 antes de coletar | pendente |

## Respostas do questionário
**Rodada 1 (2026-12-03, respondido pelo dono):**
1. Problema: "dados flutuantes"; usuários principais: prefeituras, ONGs de fomento, entre outros.
2. Prefeituras/abrangência: os 6 municípios da Microrregião de Planejamento Rio Doce [VERIFICADO — `docs/questionario-original.md` e `docs/relatorio-2.md`, extraídos dos .docx]
3. Tipos de dado: população, PIB, CNPJ, emprego formal, atores/ecossistema, potencial e lacunas [VERIFICADO — `docs/relatorio-2.md`]
4. Uso: consulta + acesso fácil via API.
5. Monetização: gratuito, tudo aberto, sem contas.

**Rodada 2 (pendente):** confirmação da interpretação de "dados flutuantes"; municípios-piloto e abrangência; tipos de dado do MVP; frequência de atualização; orçamento/prazo.
