# Project Context Template

> **Instruções:** Preencha este template ao iniciar um novo projeto. Remova as seções não aplicáveis. Mantenha este arquivo na raiz do projeto como `PROJECT_CONTEXT.md` (sem o `.template`).

---

## 1. Visão Geral do Projeto

| Campo | Detalhes |
|-------|----------|
| **Nome do Projeto** | |
| **Descrição (1-2 frases)** | |
| **Tipo** | (ex: landing page, e-commerce, dashboard, web app, API, biblioteca) |
| **Público-alvo** | |
| **Objetivo Principal** | (ex: conversão, engajamento, automação, informação) |
| **Prazo / Milestones** | |

---

## 2. Stack Tecnológica

| Camada | Tecnologia | Versão | Observações |
|--------|------------|--------|-------------|
| **Frontend** | | | |
| **Backend** | | | |
| **Database** | | | |
| **Auth** | | | |
| **Deploy/Hosting** | | | |
| **CI/CD** | | | |
| **Outros** | | | |

---

## 3. Arquitetura e Estrutura

```text
# Exemplo de estrutura esperada:
project-root/
├── src/
│   ├── components/
│   ├── pages/
│   ├── hooks/
│   ├── utils/
│   └── styles/
├── public/
├── tests/
└── docs/
```

**Padrões arquiteturais:** (ex: component-based, clean architecture, atomic design, feature-sliced)

**Convenções de nomenclatura:**
- Componentes:
- Arquivos:
- Variáveis/Funções:
- CSS Classes:

---

## 4. Design System & UI

| Aspecto | Definição |
|---------|-----------|
| **Cores Primárias** | |
| **Cores Secundárias** | |
| **Tipografia** | (font families, escala de tamanhos) |
| **Espaçamento** | (base unit, scale) |
| **Border Radius** | |
| **Sombras/Elevação** | |
| **Ícones** | (biblioteca ou custom) |
| **Componentes Base** | (Button, Input, Card, Modal, etc.) |

**Referências visuais:** (links para Figma, Storybook, ou screenshots)

**Acessibilidade (WCAG):** Nível alvo (AA/AAA), requisitos específicos

---

## 5. Funcionalidades Principais

### MVP (Must Have)
- [ ] Feature 1
- [ ] Feature 2
- [ ] Feature 3

### Nice to Have
- [ ] Feature 4
- [ ] Feature 5

### Fora de Escopo (v1)
- [ ] Feature 6

---

## 6. Regras de Negócio & Lógica de Domínio

> Descreva regras críticas, validações, fluxos de estado, permissões, etc.

- **Regra 1:**
- **Regra 2:**
- **Regra 3:**

---

## 7. Integrações Externas

| Serviço | Finalidade | Auth/Config | Status |
|---------|------------|-------------|--------|
| | | | Planejado / Em desenvolvimento / Pronto |

---

## 8. Performance & SEO

| Métrica | Target |
|---------|--------|
| **LCP** | < 2.5s |
| **INP** | < 200ms |
| **CLS** | < 0.1 |
| **TTFB** | < 600ms |
| **Lighthouse Score** | > 90 |

**SEO:** (meta tags, structured data, sitemap, robots.txt, i18n)

---

## 9. Testes e Qualidade

| Tipo | Ferramenta | Cobertura Alvo |
|------|------------|----------------|
| Unit | | |
| Integration | | |
| E2E | | |
| Visual Regression | | |
| Acessibilidade | | |
| Lint/Typecheck | | |

---

## 10. Convenções de Commits & Branches

**Commits:** (ex: Conventional Commits: `feat:`, `fix:`, `chore:`, `docs:`)

**Branches:**
- `main` / `master` — produção
- `develop` — integração
- `feature/*` — novas features
- `fix/*` — correções
- `release/*` — preparação de release
- `hotfix/*` — correções urgentes em produção

---

## 11. Variáveis de Ambiente

```env
# .env.example
VARIAVEL_EXEMPLO=valor
API_KEY=
DATABASE_URL=
```

---

## 12. Scripts Principais (package.json / Makefile / etc.)

```json
{
  "scripts": {
    "dev": "",
    "build": "",
    "preview": "",
    "test": "",
    "lint": "",
    "typecheck": "",
    "format": ""
  }
}
```

---

## 13. Documentação Relacionada

- [ ] README.md
- [ ] ARCHITECTURE.md
- [ ] CONTRIBUTING.md
- [ ] CHANGELOG.md
- [ ] API_DOCS.md
- [ ] DESIGN_SYSTEM.md

---

## 14. Contatos & Responsáveis

| Papel | Nome | Contato |
|-------|------|---------|
| Product Owner | | |
| Tech Lead | | |
| Design | | |
| QA | | |
| DevOps | | |

---

## 15. Observações Adicionais

> Riscos conhecidos, decisões técnicas adiadas, debt técnico, dependências críticas, etc.

---

---

*Template version: 1.0 | Atualize este template conforme a evolução dos padrões do time.*