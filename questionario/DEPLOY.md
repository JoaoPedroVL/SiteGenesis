# Deploy do backend de Questionários — Ecossistema Rio Doce Genesis 2026

Este documento explica como publicar o `questionario/` para que respondentes
remotos enviem respostas simultâneas e o dono baixe o CSV consolidado (com
codebook para SPSS/R).

O backend é **Python 3 puro (stdlib)**, sem dependências externas. Funciona em
Render, Railway e qualquer plataforma que rode `python3 server.py`.

## 1. Conteúdo da pasta `questionario/`

- `server.py` — servidor HTTP (ThreadingHTTPServer) + SQLite (`respostas.db`)
- `index.html` — frontend (usa `API_BASE` quando necessário)
- `schema.json` — definição dos 4 instrumentos (não alterar)
- `Procfile` — `web: python3 server.py $PORT` (Render/Railway)
- `requirements.txt` — vazio (stdlib)
- `DEPLOY.md` — este arquivo

## 2. Opções de hospedagem

### A) Backend + frontend na mesma instância (mais simples)

Hospede a pasta `questionario/` inteira no Render/Railway. O frontend é servido
pelo mesmo `server.py`, então as chamadas usam caminhos relativos (`/api/...`)
e funcionam sem configurar `API_BASE` nem CORS.

### B) Frontend no GitHub Pages + backend no Render/Railway (recomendado para público)

1. Faça o push do código para um repositório GitHub.
2. No Render (ou Railway), crie um **Web Service** conectado ao repositório.
   - Diretório de trabalho: `questionario/`
   - Comando de inicialização: `python3 server.py $PORT` (ou use o `Procfile`)
   - Porta: defina a variável de ambiente `PORT` (Render/Railway injetam automaticamente)
3. Defina as variáveis de ambiente:
   - `CORS_ORIGIN` = `https://seu-usuario.github.io` (ou `*` para permitir qualquer origem)
   - (opcional) `__API_BASE__` não é usada no backend; ela é lida pelo frontend via `window.__API_BASE__`
4. No GitHub Pages, sirva o `index.html` da mesma pasta. Para apontar para o backend,
   defina `window.__API_BASE__` antes de carregar o script, por exemplo no HTML
   servido pelo GitHub Pages ou via parâmetro de URL. Alternativamente, deixe o
   frontend do GitHub Pages em **modo demonstração** (`MODO_ESTATICO`), que usa
   `localStorage` (não envia para o servidor).

## 3. Variáveis de ambiente

| Variável | Valor exemplo | Obrigatória? | Descrição |
|----------|---------------|--------------|-----------|
| `PORT` | `10000` | Não (padrão 8000) | Porta do servidor |
| `CORS_ORIGIN` | `https://joaopedrovl.github.io` | Não (padrão `*`) | Origem permitida pelo CORS |

## 4. Primeiro deploy

1. Conecte o repositório ao Render/Railway.
2. Defina o diretório raiz do serviço como `questionario/`.
3. Defina `PORT` e `CORS_ORIGIN` nas variáveis de ambiente.
4. Faça deploy. O serviço ficará disponível em algo como `https://api-genesis.render.com`.
5. Teste: `https://api-genesis.render.com/health` deve retornar `{"ok": true}`.

## 5. Migração de respostas existentes (respostas.jsonl)

Se já houver um arquivo `respostas.jsonl` com respostas antigas, chame:

```
GET https://api-genesis.render.com/api/importar-jsonl
```

Isso importa todas as linhas do JSONL para o SQLite. O arquivo JSONL é mantido
apenas como backup; novas respostas gravam direto no SQLite.

## 6. Endpoints úteis

| Endpoint | Método | Descrição |
|----------|--------|-----------|
| `/health` | GET | Health check (`{"ok": true}`) |
| `/api/respostas` | POST | Envia uma resposta |
| `/api/respostas` | GET | Lista todas as respostas (JSON) |
| `/api/export` | GET | CSV consolidado (wide, BOM UTF-8, dummies) |
| `/api/codebook` | GET | Codebook em CSV |
| `/api/stats` | GET | Total geral e por instrumento (JSON) |
| `/api/importar-jsonl` | GET | Migra JSONL → SQLite |

## 7. Cuidados

- O banco SQLite (`respostas.db`) é um arquivo no disco. No Render/Railway, o
  disco é efêmero em alguns planos: respostas podem ser perdidas após
  reinicialização. Para produção duradoura, disque um volume persistente ou
  migre para PostgreSQL no futuro.
- Não armazene dados pessoais sensíveis (CPF, nome completo, telefone) nas
  respostas — o schema já evita isso por padrão.
- O `CORS_ORIGIN` padrão é `*` (qualquer origem). Restrinja ao domínio do
  GitHub Pages se desejar maior controle.
