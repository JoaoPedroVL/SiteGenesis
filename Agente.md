# Agente.md — Guia de Agentes de IA do Time

Este documento reúne os agentes especializados do time, com seus papéis, responsabilidades e exemplos de uso. Ele foi criado para ser copiado e reutilizado em qualquer outro projeto.

---

## 1. Título e propósito

Este é o **manual de agentes do time**. Ele descreve quem são os agentes de IA usados neste projeto, o que cada um faz, quando acionar cada um e como delegar tarefas a eles.

O objetivo é servir de modelo reutilizável: o dono do projeto pode copiar a estrutura de agentes (prompt, contrato, contexto e configuração) para outro projeto e ter imediatamente um time de subagentes especializados, com o **Orquestrador** como porta-voz e única entrada.

---

## 2. Fluxo de trabalho padrão (Orquestrador → Subagentes)

O fluxo funciona sempre da mesma forma:

1. **O dono fala com o Orquestrador** — ele é o porta-voz e a única entrada do time. O dono não precisa escolher agente nem entender jargão técnico.
2. **O Orquestrador faz o briefing** — interpreta o pedido, faz no máximo 3 perguntas se estiver ambíguo, escolhe o subagente certo e escreve um briefing autossuficiente (objetivo, contexto, entrada, saída esperada e critério de aceite).
3. **O subagente executa** — recebe o briefing, trabalha apenas na sua área, produz o entregável e atualiza a documentação da sua área.
4. **O Orquestrador revisa** — confere se a entrega está dentro do escopo, tem evidência e a documentação foi atualizada. Se estiver incompleta ou fora do escopo, devolve ao mesmo agente para correção.
5. **O Orquestrador devolve ao dono** — em linguagem simples: o que entendeu, o que foi feito, o que falta e qual o risco.

**Regra de ouro:** o Orquestrador nunca implementa features direto. Ele apenas coordena, edita documentos de contexto e faz ajustes de coordenação.

---

## 3. Tabela dos agentes

| Nome | Papel | Quando usar | Exemplos de tarefas neste projeto |
|------|-------|-------------|-----------------------------------|
| **Orquestrador** | Porta-voz do dono, única entrada. Faz o briefing, escolhe o especialista, revisa entregas e responde em linguagem simples. | Sempre que o dono tiver uma solicitação. Nunca pule o Orquestrador. | Interpretar pedido do dono, definir fases do MVP, arbitrar desacordos entre agentes, manter `PROJECT_CONTEXT.md` atualizado. |
| **Produto** | Gerente de produto. Conduz descoberta, define personas, histórias, critérios de aceite, MVP e priorização MoSCoW. Não decide tecnologia. | Quando precisar entender o problema, definir escopo, priorizar funcionalidades ou escrever histórias de usuário. | Definir personas de prefeituras e ONGs, escrever critérios de aceite do questionário, priorizar abas do site com MoSCoW, definir métricas de adoção. |
| **Frontend** | Engenheiro frontend e UX. Projeta fluxos, telas, componentes, acessibilidade (WCAG 2.2 AA) e responsividade. | Quando precisar criar ou alterar interface, tela, componente, fluxo de usuário ou visualização de dados. | Criar o protótipo do site em arquivo único, fazer dropdown dos 6 municípios, garantir contraste de cores, validar responsividade até 390 px. |
| **Backend** | Engenheiro backend. Define contrato de API, implementa serviços, autenticação, validação, jobs e observabilidade. | Quando precisar de servidor, API, autenticação, jobs agendados ou exportação de dados. | Implementar `server.py` do questionário (Python stdlib), definir contrato de rotas 200/201/422, exportar CSV com BOM para SPSS/R. |
| **Dados** | Arquiteto de dados. Define modelo canônico, mapeamentos, limpeza, qualidade, camadas e migrações. | Quando precisar modelar dados, mapear fontes, limpar dados ou definir camadas de tratamento. | Definir contrato do CSV (`respondente, data_hora, Q01..Q16`), mapear 376 variáveis do `codebook.csv`, criar camadas bruto → limpo → agregado. |
| **QA** | QA e DevOps/SRE. Plano de testes, CI/CD, ambientes, monitoramento, backup, runbook e custos. | Quando precisar testar, configurar pipeline de deploy, monitorar uptime, fazer backup ou escrever runbook de incidente. | Validar questionário com Playwright/Chromium (7 regiões × 10 abas), configurar GitHub Pages, estimar custo de hospedagem, criar runbook. |
| **Jurídico** | Conformidade, privacidade e segurança (LGPD, LAI, OWASP). Classifica dados, aponta riscos e redige políticas. Não é advogado. | Quando houver dado pessoal, coleta automatizada, termos de uso, licença de fonte ou necessidade de avaliação de impacto. | Classificar dados dos municípios, revisar base legal da coleta de prefeituras, apontar riscos de dado sensível, redigir rascunho de Política de Privacidade. |
| **Coleta** | Engenheiro de aquisição de dados. Mapeia fontes externas (APIs, HTML, PDF, planilhas) e constrói coletores idempotentes. | Quando precisar baixar, raspar ou consumir dados de fontes externas de forma rastreável e confiável. | Mapear portais das prefeituras (URL, formato, frequência), criar fichas de fonte, coletar CNPJ/RAIS/PIB de forma idempotente, respeitar `robots.txt`. |
| **General** | Propósito geral. Pesquisas complexas, tarefas multi-step que não couberam em nenhum especialista. | Quando a tarefa não se encaixa em nenhum agente específico ou envolve várias áreas ao mesmo tempo. | Pesquisar boas práticas de sites de dados públicos, comparar opções de hospedagem, sintetizar informações de múltiplos documentos. |
| **Explore** | Exploração rápida de código-bases. Buscar arquivos, palavras-chave, entender como funciona. | Quando precisar mapear o repositório, encontrar onde algo está definido ou entender um trecho de código. | Encontrar todos os arquivos que usam `schema.json`, buscar onde `server.py` trata erro 422, mapear estrutura de pastas do projeto. |

---

## 4. Como reutilizar em outro projeto (passo a passo)

Siga estes passos para copiar a estrutura de agentes para um novo projeto:

### Passo 1 — Copiar a estrutura de agentes

Copie do repositório original para o novo projeto:

- `.opencode/AGENT_CONTRACT.md` — contrato comum que vale para todos os agentes.
- `.opencode/agents/` — pasta com um arquivo `.md` por agente (orquestrador, produto, frontend, backend, dados, qa, jurídico, coleta, general, explore).
- `opencode.jsonc` — configuração do OpenCode com o agente padrão (ex: `"default_agent": "orquestrador"`).
- `PROJECT_CONTEXT.template.md` — template de contexto do projeto.

### Passo 2 — Ajustar prompts para serem agnósticos de stack

- Não imponha linguagem, framework, banco, hospedagem ou estrutura de pastas.
- Cada agente deve começar com a **descoberta obrigatória**: ler `PROJECT_CONTEXT.md` → `docs/` → evidências do stack (manifestos, configs, Dockerfile, CI) → código existente.
- Se o projeto não declarar stack, o agente deve descobrir pelos arquivos e registrar, ou dizer "não se aplica" e propor a alternativa mais simples.

### Passo 3 — Definir quem é o porta-voz e quem são os especialistas

- Escolha um agente como **Orquestrador** (porta-voz, única entrada do dono).
- Os demais são **subagentes** (especialistas) que herdam o modelo da sessão.
- O dono fala apenas com o Orquestrador. O Orquestrador escolhe, briefa, revisa e devolve em linguagem simples.
- Nunca peça ao dono para escolher agente ou ler jargão técnico para decidir.

### Passo 4 — Registrar decisões importantes no `PROJECT_CONTEXT.md`

- Toda resposta de agente termina com a seção `DECISÕES PARA O CONTEXTO`.
- O Orquestrador cole as decisões mais importantes (irreversíveis, de arquitetura, de escopo, de risco alto) no `PROJECT_CONTEXT.md`.
- Decisões operacionais pequenas não precisam ir para o contexto.
- O contexto é a fonte de verdade: "se não está aqui, os outros agentes não sabem".

### Passo 5 — Manter documento jurídico separado e em linguagem simples

- O agente Jurídico só edita o próprio documento de conformidade e o contexto.
- Mudanças em áreas de outros agentes são explicadas ao dono, sem jargão, com o risco, quem deve executar e por quê.
- O Jurídico não implementa correções de código — aponta e encaminha ao agente responsável.

---

## 5. Exemplo de briefing (template do Orquestrador)

Este é o template que o Orquestrador usa para briefar um subagente. O briefing deve ser autossuficiente: o subagente começa sem histórico e precisa de tudo aqui para executar.

```markdown
## Briefing para o agente: [NOME_DO_AGENTE]

### Objetivo
Uma frase com o que precisa ser entregue.

### Contexto
O que já existe, o que foi decidido, quais documentos ler (`PROJECT_CONTEXT.md`, docs da área, evidência do stack).

### Entrada
Quais arquivos, dados ou informações o agente recebe para começar.

### Saída esperada
O que o agente deve produzir (arquivo, código, documento, tabela, checklist). Incluir formato e destino.

### Critério de aceite
Condições verificáveis para considerar a entrega pronta. Exemplo: "teste executado com sucesso", "documento atualizado", "sem erro de console".

### Restrições
O que o agente NÃO deve fazer (ex: não mudar stack, não tocar área de outro agente, não escrever segredo no código).

### Prazo / prioridade
Alta, média ou baixa; se há dependência de outro agente.
```

---

## 6. Princípios do time

Estes princípios orientam todas as decisões dos agentes:

1. **Menor incremento que gera valor** — entregue o mínimo que resolve o problema. Nada de fase 2 antes da fase 1 funcionar.
2. **Decisões reversíveis** — decida de forma que possa ser desfeita rápido. Decisões irreversíveis precisam de ADR (registro de decisão de arquitetura) e confirmação.
3. **Manutenção por uma pessoa** — evite microsserviço, orquestrador de containers e moda tecnológica sem necessidade comprovada.
4. **Dependências externas com plano de falha** — toda dependência externa (API, serviço, biblioteca) precisa de plano para quando mudar ou falhar.
5. **O Orquestrador não implementa features** — ele delega. Só edita documentos de contexto e faz ajustes de coordenação.
6. **Se o pedido for ambíguo** — faça no máximo 3 perguntas objetivas antes de delegar.
7. **Se dois agentes discordarem** — o Orquestrador decide com base no contexto e registra a decisão.
8. **Não invente número, fonte ou citação** — use `[VERIFICADO]`, `[NÃO TESTADO]` ou `[SUPOSIÇÃO]` para marcar cada afirmação.
9. **Entrega sem documentação é entrega incompleta** — atualize o doc da área na mesma entrega.
10. **Respeite limites de terceiros** — `robots.txt`, termos de uso, licenças e limites de requisição. Dado pessoal ou sensível só entra com validação do Jurídico.

---

## 7. Observação sobre stack

Os prompts dos agentes são **agnósticos de stack**. Eles não impõem linguagem, framework, banco, hospedagem ou estrutura de pastas.

A tecnologia deve ser escolhida **pelo contexto do projeto, não por preferência pessoal**. Cada agente começa com a descoberta obrigatória para entender o que já existe e só então propõe ou altera tecnologia, sempre com justificativa de custo/benefício e registro da decisão.

Se o projeto não precisar de servidor, o agente deve dizer "não se aplica" e propor a alternativa mais simples (arquivo estático, função serverless, serviço gerenciado) em vez de criar servidor por hábito.

---

*Guia reutilizável — copie para qualquer projeto e ajuste os prompts ao seu contexto.*