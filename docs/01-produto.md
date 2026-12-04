# 01 — Produto (Fase 0: Descoberta)

> ⚠️ **ATENÇÃO:** as seções "Questionário web" e "App web com back-end" abaixo são a **versão genérica antiga**, substituída pelo app fiel em `questionario/` (index.html + schema.json + server.py), construído a partir de `docs/questionario-original.md`. Mantido aqui apenas como histórico.

Status: **rodada 2 em andamento** (2026-12-03). Fonte: respostas do dono + 2 documentos .docx ainda não lidos (pendentes).

## O que sabemos [VERIFICADO — respostas do dono]

- **Problema:** dados "flutuantes" (instáveis/dispersos) — [SUPOSIÇÃO] no contexto do Ecossistema Rio Doce: recursos, projetos e informações da bacia que mudam sem rastreabilidade central.
- **Usuários principais:** prefeituras, ONGs de fomento, "entre outros".
- **Acesso:** consulta no site + API fácil.
- **Modelo:** gratuito, sem login, sem área paga.

## Documentos de referência (pendentes de leitura)

- `Questionários 1 Preliminar Ecossistema Rio Doce Genesis 2026.docx` — define prefeituras/abrangência. **[NÃO LIDO]**
- `Relatório 2 Preliminar Ecossistema Rio Doce Genesis 2026.docx` — define tipos de dado. **[NÃO LIDO]**
- Pendência: dono exportar para `.md`/`.pdf` ou colar o texto.

## Personas preliminares [SUPOSIÇÃO]

| Persona | O que precisa | Benefício |
|---|---|---|
| Prefeitura (gestor) | Ver seus próprios dados publicados e atualizados | Transparência e prestação de contas facilitada |
| ONG de fomento | Acompanhar para onde vão os recursos, com dados confiáveis | Decisões de fomento com base em dados |
| Cidadão / jornalista / pesquisador | Consultar e cruzar dados da bacia | Fiscalização e controle social |

## Perguntas em aberto (rodada 2, máx. 5)

1. Confirma: "dados flutuantes" = recursos/financiamentos/projetos da bacia do Rio Doce que mudam no tempo e ficam dispersos? Ou é outra coisa?
2. Conteúdo do Questionário 1 e do Relatório 2 (cole o texto ou exporte para PDF/MD).
3. Quais municípios entram primeiro (bacia do Rio Doce — MG/ES?) e qual a abrangência futura?
4. Quais tipos de dado no MVP (recursos repassados, projetos, despesas, convênios, obras, meio ambiente)?
5. Frequência de atualização desejada e orçamento/prazo do MVP?

## MVP (proposta preliminar [SUPOSIÇÃO])

1 município-piloto + 1 tipo de dado no ciclo completo (coleta → banco → API → tela → deploy), tudo aberto e gratuito, com API pública desde o dia 1.

## Questionário 1 (pronto para preencher — cole no .docx depois)

> Itens marcados **[RESPONDIDO]** já foram respondidos na rodada 1. Responda direto embaixo de cada pergunta.

### A. Problema e visão
1. Descreva em 2–3 frases o problema dos "dados flutuantes" que o site resolve. O que muda, onde fica disperso, por que atrapalha hoje?
   > _Resposta:_
2. **[RESPONDIDO]** Usuários principais: prefeituras, ONGs de fomento e demais interessados. Há algum prioritário entre eles?
   > _Resposta:_
3. Qual o diferencial do site frente a consultar cada fonte direto (portal da prefeitura, dados.gov.br)?
   > _Resposta:_

### B. Abrangência geográfica
4. Quais municípios entram primeiro no piloto (1–3) e por quê?
   > _Resposta:_
5. Abrangência futura: só bacia do Rio Doce (MG/ES), estados inteiros ou país?
   > _Resposta:_

### C. Tipos de dado
6. Quais tipos de dado o site mostra? Marque MVP vs. depois:
   - [ ] recursos/valores repassados a municípios (fomento)
   - [ ] projetos financiados (status, executor, valores)
   - [ ] convênios e contratos
   - [ ] despesas e receitas municipais
   - [ ] licitações
   - [ ] obras
   - [ ] dados ambientais da bacia (qualidade da água, monitoramento)
   - [ ] outros: ________
7. Quais 1–2 tipos de dado entram no ciclo completo do piloto (coleta → banco → API → tela)?
   > _Resposta:_

### D. Uso do site
8. **[RESPONDIDO]** Consulta no site + API fácil (requisito).
   8.1 A API é só leitura (GET) ou também recebe dados (prefeituras enviando seus dados)?
   > _Resposta:_
9. Além de consultar: precisa de alertas por e-mail, comparações entre municípios, relatórios para download, dashboards?
   > _Resposta:_

### E. Modelo e acesso
10. **[RESPONDIDO]** 100% gratuito, sem contas, sem área paga. Confirmado?
    > _Resposta:_

### F. Dados e fontes
11. Já existe fonte oficial ou parceria (ex.: Fundação Renova, portais de transparência, dados abertos)? Quais?
    > _Resposta:_
12. Frequência de atualização por tipo de dado: diária / semanal / mensal / sob demanda?
    > _Resposta:_

### G. Entrega e sustentação
13. Prazo para o MVP no ar? (ex.: 4 semanas, 2 meses)
    > _Resposta:_
14. Orçamento mensal para hospedagem e ferramentas? (ex.: R$ 0–50, R$ 50–200)
    > _Resposta:_
15. Quem mantém o sistema depois de pronto?
    > _Resposta:_
16. Como medir sucesso em 6 meses? (municípios cobertos, acessos, usos da API)
    > _Resposta:_

### Ligação com o Relatório 2
- Cole aqui um resumo do `Relatório 2 Preliminar Ecossistema Rio Doce Genesis 2026.docx` (tipos de dado e fontes) ou exporte para `.md`:
  > _Resumo:_


## Métricas de sucesso (proposta preliminar [SUPOSIÇÃO])

- nº de municípios cobertos; frescor dos dados (dias desde a última coleta); buscas por semana; chamadas de API por semana; nº de fontes oficiais integradas.

## DECISÕES PARA O CONTEXTO

(ver PROJECT_CONTEXT.md — seção "Respostas do questionário", rodada 1 registrada em 2026-12-03)

## PRÓXIMO AGENTE

Dono responde a rodada 2 → depois `orquestrador` (definir MVP + arquitetura) → em seguida `coleta` + `dados`.

---

## Questionário web (entregável pronto para uso)

> **Como usar:** copie o bloco HTML abaixo para um arquivo `questionario/index.html` no projeto e abra no navegador. É página única, sem backend, sem dependências. Respostas ficam no `localStorage` do navegador e o botão **Exportar CSV** gera arquivo com colunas `respondente,data_hora,Q01..Q16`, valores inteiros **1–6**, com BOM UTF-8 (abre direto no Excel/SPSS; no R: `read.csv("arquivo.csv")`).

```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Questionário — Ecossistema Rio Doce Genesis 2026</title>
<style>
  :root { --bg:#f4f6f8; --card:#fff; --ink:#1f2937; --muted:#6b7280; --accent:#0e7490; --line:#d1d5db; }
  * { box-sizing:border-box; }
  body { margin:0; font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; background:var(--bg); color:var(--ink); line-height:1.5; }
  header { background:var(--accent); color:#fff; padding:1.25rem 1rem; text-align:center; }
  header h1 { margin:0; font-size:1.25rem; }
  header p { margin:.35rem 0 0; font-size:.9rem; opacity:.9; }
  main { max-width:860px; margin:1.5rem auto; padding:0 1rem 4rem; }
  .card { background:var(--card); border:1px solid var(--line); border-radius:10px; padding:1.25rem; margin-bottom:1rem; }
  .meta label { display:block; font-weight:600; margin-bottom:.25rem; font-size:.9rem; }
  .meta input { width:100%; padding:.55rem .7rem; border:1px solid var(--line); border-radius:8px; font-size:1rem; }
  .q { border-top:1px solid var(--line); padding-top:1rem; margin-top:1rem; }
  .q:first-of-type { border-top:none; padding-top:0; margin-top:0; }
  .q .enunciado { font-weight:600; margin-bottom:.6rem; }
  .escala { display:flex; gap:.35rem; flex-wrap:wrap; }
  .escala label { flex:1 1 0; min-width:44px; text-align:center; cursor:pointer; border:1px solid var(--line); border-radius:8px; padding:.5rem 0; font-weight:600; user-select:none; position:relative; }
  .escala input { position:absolute; opacity:0; pointer-events:none; }
  .escala label:hover { border-color:var(--accent); }
  .escala input:checked + span { display:block; background:var(--accent); color:#fff; border-radius:7px; margin:-1px; padding:.5rem 0; }
  .legenda { display:flex; justify-content:space-between; font-size:.78rem; color:var(--muted); margin-top:.35rem; }
  .acoes { display:flex; gap:.75rem; flex-wrap:wrap; align-items:center; position:sticky; bottom:0; background:var(--card); border:1px solid var(--line); border-radius:10px; padding:1rem; }
  button { background:var(--accent); color:#fff; border:none; border-radius:8px; padding:.7rem 1.2rem; font-size:1rem; font-weight:600; cursor:pointer; }
  button.secundario { background:#fff; color:var(--accent); border:1px solid var(--accent); }
  button:hover { filter:brightness(1.08); }
  #status { font-size:.9rem; color:var(--muted); }
  #progresso { font-size:.85rem; color:var(--accent); font-weight:600; }
  .erro { color:#b91c1c; font-size:.85rem; min-height:1.2em; }
  table { border-collapse:collapse; width:100%; font-size:.85rem; margin-top:.75rem; }
  th, td { border:1px solid var(--line); padding:.35rem .5rem; text-align:left; }
  th { background:#eef2f5; }
  details summary { cursor:pointer; font-weight:600; }
</style>
</head>
<body>
<header>
  <h1>Questionário — Ecossistema Rio Doce Genesis 2026</h1>
  <p>Responda cada afirmação na escala de 1 a 6. As respostas ficam salvas neste navegador e podem ser exportadas em CSV (formato 1–6, pronto para SPSS/R).</p>
</header>
<main>
  <div class="card meta">
    <label for="respondente">Código do respondente (opcional — ex.: P001, ONG03)</label>
    <input id="respondente" placeholder="ex.: P001" autocomplete="off">
    <p id="progresso">0 de 16 respondidas</p>
  </div>
  <form id="form" class="card"></form>
  <p class="erro" id="erro"></p>
  <div class="acoes">
    <button type="button" id="salvar">Salvar resposta</button>
    <button type="button" class="secundario" id="exportar">Exportar CSV</button>
    <button type="button" class="secundario" id="limpar">Apagar respostas deste navegador</button>
    <span id="status"></span>
  </div>
  <div class="card">
    <details>
      <summary>Respostas coletadas neste navegador (<span id="contagem">0</span>)</summary>
      <div id="tabela"></div>
    </details>
  </div>
</main>
<script>
const ESCALA = [1,2,3,4,5,6];
const LEGENDA_MIN = "Discordo totalmente / Nada importante";
const LEGENDA_MAX = "Concordo totalmente / Muito importante";
const PERGUNTAS = [
  ["Q01","Consigo hoje encontrar, em um só lugar, os dados sobre recursos e projetos da bacia do Rio Doce."],
  ["Q02","Os dados que encontro hoje são confiáveis e não mudam sem aviso (não são 'flutuantes')."],
  ["Q03","Sei exatamente de onde vêm os dados que consulto (fonte clara)."],
  ["Q04","Consigo acompanhar para quais prefeituras/municípios vão os recursos de fomento."],
  ["Q05","Consigo ver o status e os valores dos projetos financiados na região."],
  ["Q06","Consigo consultar convênios e contratos firmados com o poder público."],
  ["Q07","Consigo consultar despesas e receitas dos municípios da bacia."],
  ["Q08","Consigo consultar licitações realizadas pelos municípios."],
  ["Q09","Consigo consultar obras públicas (andamento, valores, empresa responsável)."],
  ["Q10","Consigo consultar dados ambientais da bacia (qualidade da água, monitoramento)."],
  ["Q11","Ter acesso fácil a uma API com esses dados é importante para o meu trabalho."],
  ["Q12","Preciso comparar dados entre municípios diferentes."],
  ["Q13","Preciso receber alertas quando os dados mudarem (e-mail ou notificação)."],
  ["Q14","Preciso baixar relatórios prontos (PDF/CSV) além de consultar na tela."],
  ["Q15","A atualização dos dados precisa ser frequente (diária ou semanal)."],
  ["Q16","Acesso gratuito e sem cadastro é essencial para eu usar a plataforma."]
];
const STORE_KEY = "rio-doce-genesis-2026-respostas-v1";
const form = document.getElementById("form");
PERGUNTAS.forEach(([id, texto]) => {
  const div = document.createElement("div");
  div.className = "q";
  div.innerHTML = '<p class="enunciado">' + id + '. ' + texto + '</p>' +
    '<div class="escala" role="radiogroup" aria-label="' + id + '">' +
    ESCALA.map(n => '<label><input type="radio" name="' + id + '" value="' + n + '"><span>' + n + '</span></label>').join("") +
    '</div><div class="legenda"><span>1 — ' + LEGENDA_MIN + '</span><span>6 — ' + LEGENDA_MAX + '</span></div>';
  form.appendChild(div);
});
function lerStore(){ try { return JSON.parse(localStorage.getItem(STORE_KEY)) || []; } catch { return []; } }
function salvarStore(l){ localStorage.setItem(STORE_KEY, JSON.stringify(l)); }
function respostasAtuais(){
  const d = {};
  for (const [id] of PERGUNTAS) {
    const sel = form.querySelector('input[name="' + id + '"]:checked');
    d[id] = sel ? Number(sel.value) : null;
  }
  return d;
}
function atualizarProgresso(){
  const r = respostasAtuais();
  const n = Object.values(r).filter(v => v !== null).length;
  document.getElementById("progresso").textContent = n + " de " + PERGUNTAS.length + " respondidas";
}
function renderTabela(){
  const lista = lerStore();
  document.getElementById("contagem").textContent = lista.length;
  const div = document.getElementById("tabela");
  if (!lista.length) { div.innerHTML = "<p>Nenhuma resposta salva ainda.</p>"; return; }
  const cols = ["respondente","data_hora"].concat(PERGUNTAS.map(p => p[0]));
  div.innerHTML = "<table><thead><tr>" + cols.map(c => "<th>" + c + "</th>").join("") + "</tr></thead><tbody>" +
    lista.map(r => "<tr>" + cols.map(c => "<td>" + (r[c] ?? "") + "</td>").join("") + "</tr>").join("") +
    "</tbody></table>";
}
function csvEscape(v){ const s = String(v ?? ""); return /[",\n]/.test(s) ? '"' + s.replace(/"/g,'""') + '"' : s; }
function status(msg){ document.getElementById("status").textContent = msg; setTimeout(() => { document.getElementById("status").textContent = ""; }, 6000); }
function exportarCSV(){
  const lista = lerStore();
  if (!lista.length) { status("Nada para exportar ainda."); return; }
  const cols = ["respondente","data_hora"].concat(PERGUNTAS.map(p => p[0]));
  const csv = [cols.join(",")].concat(lista.map(r => cols.map(c => csvEscape(r[c])).join(","))).join("\n");
  const blob = new Blob(["﻿" + csv], { type: "text/csv;charset=utf-8;" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "questionario-rio-doce-genesis-2026.csv";
  a.click();
  URL.revokeObjectURL(a.href);
  status("CSV exportado com " + lista.length + " resposta(s). Valores inteiros 1–6.");
}
document.getElementById("salvar").addEventListener("click", () => {
  const erro = document.getElementById("erro");
  const r = respostasAtuais();
  const faltando = PERGUNTAS.map(p => p[0]).filter(id => r[id] === null);
  if (faltando.length) { erro.textContent = "Faltam " + faltando.length + " pergunta(s): " + faltando.join(", "); return; }
  erro.textContent = "";
  for (const v of Object.values(r)) {
    if (!Number.isInteger(v) || v < 1 || v > 6) { erro.textContent = "Valor fora da escala 1–6. Abortando."; return; }
  }
  const lista = lerStore();
  lista.push({ respondente: document.getElementById("respondente").value.trim() || ("anon-" + Date.now()), data_hora: new Date().toISOString(), ...r });
  salvarStore(lista);
  form.reset(); atualizarProgresso(); renderTabela();
  status("Resposta salva neste navegador.");
});
document.getElementById("exportar").addEventListener("click", exportarCSV);
document.getElementById("limpar").addEventListener("click", () => {
  if (!confirm("Apagar todas as respostas salvas neste navegador?")) return;
  localStorage.removeItem(STORE_KEY); form.reset(); atualizarProgresso(); renderTabela();
  status("Respostas apagadas.");
});
form.addEventListener("change", atualizarProgresso);
atualizarProgresso(); renderTabela();
</script>
</body>
</html>
```

**Contrato do CSV exportado** (o que o SPSS/R vão receber):

| Coluna | Tipo | Conteúdo |
|---|---|---|
| `respondente` | texto | código informado (ou `anon-<timestamp>`) |
| `data_hora` | ISO 8601 | momento do envio |
| `Q01`…`Q16` | inteiro 1–6 | resposta na escala; vazio se não respondida |

No R: `df <- read.csv("questionario-rio-doce-genesis-2026.csv")` — as colunas Q01–Q16 já chegam como `integer`. No SPSS: abrir o CSV direto (BOM UTF-8 já incluso).

---

## App web com back-end (front + back) — versão definitiva

Esta é a versão que grava **no servidor**, com um `respostas.csv` único compartilhado (não depende do navegador de cada respondente). Rode o comando abaixo para materializar os dois arquivos:

```bash
python3 - <<'PY'
import pathlib, re
md = pathlib.Path("docs/01-produto.md").read_text(encoding="utf-8")
html = re.findall(r"```html\n(.*?)\n```", md, re.S)[-1]
py = re.findall(r"```python\n(.*?)\n```", md, re.S)[-1]
d = pathlib.Path("questionario"); d.mkdir(parents=True, exist_ok=True)
(d / "index.html").write_text(html + "\n", encoding="utf-8")
(d / "server.py").write_text(py + "\n", encoding="utf-8")
print("Criados:", ", ".join(str(p) for p in sorted(d.iterdir())))
PY
```

Depois: `cd questionario && python3 server.py` → abra http://localhost:8000.

### `questionario/index.html` (front)

```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Questionário — Ecossistema Rio Doce Genesis 2026</title>
<style>
  :root { --bg:#f4f6f8; --card:#fff; --ink:#1f2937; --muted:#6b7280; --accent:#0e7490; --line:#d1d5db; }
  * { box-sizing:border-box; }
  body { margin:0; font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; background:var(--bg); color:var(--ink); line-height:1.5; }
  header { background:var(--accent); color:#fff; padding:1.25rem 1rem; text-align:center; }
  header h1 { margin:0; font-size:1.25rem; }
  header p { margin:.35rem 0 0; font-size:.9rem; opacity:.9; }
  main { max-width:860px; margin:1.5rem auto; padding:0 1rem 4rem; }
  .card { background:var(--card); border:1px solid var(--line); border-radius:10px; padding:1.25rem; margin-bottom:1rem; }
  .meta label { display:block; font-weight:600; margin-bottom:.25rem; font-size:.9rem; }
  .meta input { width:100%; padding:.55rem .7rem; border:1px solid var(--line); border-radius:8px; font-size:1rem; }
  .q { border-top:1px solid var(--line); padding-top:1rem; margin-top:1rem; }
  .q:first-of-type { border-top:none; padding-top:0; margin-top:0; }
  .q .enunciado { font-weight:600; margin-bottom:.6rem; }
  .escala { display:flex; gap:.35rem; flex-wrap:wrap; }
  .escala label { flex:1 1 0; min-width:44px; text-align:center; cursor:pointer; border:1px solid var(--line); border-radius:8px; padding:.5rem 0; font-weight:600; user-select:none; position:relative; }
  .escala input { position:absolute; opacity:0; pointer-events:none; }
  .escala label:hover { border-color:var(--accent); }
  .escala input:checked + span { display:block; background:var(--accent); color:#fff; border-radius:7px; margin:-1px; padding:.5rem 0; }
  .legenda { display:flex; justify-content:space-between; font-size:.78rem; color:var(--muted); margin-top:.35rem; }
  .acoes { display:flex; gap:.75rem; flex-wrap:wrap; align-items:center; position:sticky; bottom:0; background:var(--card); border:1px solid var(--line); border-radius:10px; padding:1rem; }
  button { background:var(--accent); color:#fff; border:none; border-radius:8px; padding:.7rem 1.2rem; font-size:1rem; font-weight:600; cursor:pointer; }
  button.secundario { background:#fff; color:var(--accent); border:1px solid var(--accent); }
  button:hover { filter:brightness(1.08); }
  button:disabled { opacity:.6; cursor:wait; }
  #status { font-size:.9rem; color:var(--muted); }
  #progresso { font-size:.85rem; color:var(--accent); font-weight:600; }
  .erro { color:#b91c1c; font-size:.9rem; min-height:1.2em; }
  .rodape { text-align:center; font-size:.85rem; color:var(--muted); }
  .rodape a { color:var(--accent); }
</style>
</head>
<body>
<header>
  <h1>Questionário — Ecossistema Rio Doce Genesis 2026</h1>
  <p>Responda cada afirmação de 1 a 6. O envio grava a resposta no servidor; o CSV completo fica disponível para download.</p>
</header>
<main>
  <div class="card meta">
    <label for="respondente">Código do respondente (opcional — ex.: P001, ONG03)</label>
    <input id="respondente" placeholder="ex.: P001" autocomplete="off">
    <p id="progresso">0 de 16 respondidas</p>
  </div>

  <form id="form" class="card"></form>
  <p class="erro" id="erro"></p>

  <div class="acoes">
    <button type="button" id="salvar">Enviar resposta</button>
    <button type="button" class="secundario" id="exportar">Baixar CSV (todas as respostas)</button>
    <span id="status"></span>
  </div>

  <p class="rodape"><a href="/api/export">/api/export</a> · <a href="/api/respostas">/api/respostas</a> · respostas em <code>respostas.csv</code></p>
</main>

<script>
const ESCALA = [1,2,3,4,5,6];
const LEGENDA_MIN = "Discordo totalmente / Nada importante";
const LEGENDA_MAX = "Concordo totalmente / Muito importante";
const PERGUNTAS = [
  ["Q01","Consigo hoje encontrar, em um só lugar, os dados sobre recursos e projetos da bacia do Rio Doce."],
  ["Q02","Os dados que encontro hoje são confiáveis e não mudam sem aviso (não são 'flutuantes')."],
  ["Q03","Sei exatamente de onde vêm os dados que consulto (fonte clara)."],
  ["Q04","Consigo acompanhar para quais prefeituras/municípios vão os recursos de fomento."],
  ["Q05","Consigo ver o status e os valores dos projetos financiados na região."],
  ["Q06","Consigo consultar convênios e contratos firmados com o poder público."],
  ["Q07","Consigo consultar despesas e receitas dos municípios da bacia."],
  ["Q08","Consigo consultar licitações realizadas pelos municípios."],
  ["Q09","Consigo consultar obras públicas (andamento, valores, empresa responsável)."],
  ["Q10","Consigo consultar dados ambientais da bacia (qualidade da água, monitoramento)."],
  ["Q11","Ter acesso fácil a uma API com esses dados é importante para o meu trabalho."],
  ["Q12","Preciso comparar dados entre municípios diferentes."],
  ["Q13","Preciso receber alertas quando os dados mudarem (e-mail ou notificação)."],
  ["Q14","Preciso baixar relatórios prontos (PDF/CSV) além de consultar na tela."],
  ["Q15","A atualização dos dados precisa ser frequente (diária ou semanal)."],
  ["Q16","Acesso gratuito e sem cadastro é essencial para eu usar a plataforma."]
];
const STORE_KEY = "rio-doce-genesis-2026-respostas-v1";
const form = document.getElementById("form");

PERGUNTAS.forEach(function(p){
  const div = document.createElement("div");
  div.className = "q";
  div.innerHTML = '<p class="enunciado">' + p[0] + '. ' + p[1] + '</p>' +
    '<div class="escala" role="radiogroup" aria-label="' + p[0] + '">' +
    ESCALA.map(function(n){ return '<label><input type="radio" name="' + p[0] + '" value="' + n + '"><span>' + n + '</span></label>'; }).join("") +
    '</div><div class="legenda"><span>1 — ' + LEGENDA_MIN + '</span><span>6 — ' + LEGENDA_MAX + '</span></div>';
  form.appendChild(div);
});

function respostasAtuais(){
  const d = {};
  PERGUNTAS.forEach(function(p){
    const sel = form.querySelector('input[name="' + p[0] + '"]:checked');
    d[p[0]] = sel ? Number(sel.value) : null;
  });
  return d;
}
function atualizarProgresso(){
  const r = respostasAtuais();
  const n = Object.keys(r).filter(function(k){ return r[k] !== null; }).length;
  document.getElementById("progresso").textContent = n + " de " + PERGUNTAS.length + " respondidas";
}
function status(msg){ document.getElementById("status").textContent = msg; }
function csvEscape(v){ const s = String(v == null ? "" : v); return /[",\n]/.test(s) ? '"' + s.replace(/"/g,'""') + '"' : s; }
function baixarCSVLocal(){
  const lista = JSON.parse(localStorage.getItem(STORE_KEY) || "[]");
  if (!lista.length) { status("Nada para exportar ainda."); return; }
  const cols = ["respondente","data_hora"].concat(PERGUNTAS.map(function(p){ return p[0]; }));
  const csv = [cols.join(",")].concat(lista.map(function(r){ return cols.map(function(c){ return csvEscape(r[c]); }).join(","); })).join("\n");
  const blob = new Blob(["﻿" + csv], { type: "text/csv;charset=utf-8;" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "questionario-rio-doce-genesis-2026.csv";
  a.click();
  URL.revokeObjectURL(a.href);
  status("CSV local exportado com " + lista.length + " resposta(s).");
}

document.getElementById("salvar").addEventListener("click", function(){
  const btn = this;
  const erro = document.getElementById("erro");
  const r = respostasAtuais();
  const faltando = PERGUNTAS.map(function(p){ return p[0]; }).filter(function(id){ return r[id] === null; });
  if (faltando.length) { erro.textContent = "Faltam " + faltando.length + " pergunta(s): " + faltando.join(", "); return; }
  erro.textContent = "";
  for (const k in r) {
    const v = r[k];
    if (!Number.isInteger(v) || v < 1 || v > 6) { erro.textContent = "Valor fora da escala 1–6. Abortando."; return; }
  }
  const payload = { respondente: document.getElementById("respondente").value.trim() };
  for (const k in r) payload[k] = r[k];

  btn.disabled = true;
  status("Enviando...");
  fetch("/api/respostas", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  }).then(function(resp){
    return resp.json().then(function(corpo){ return { ok: resp.ok, corpo: corpo }; });
  }).then(function(x){
    if (!x.ok) throw new Error(x.corpo && x.corpo.erro ? x.corpo.erro : "falha no envio");
    form.reset();
    atualizarProgresso();
    status("Resposta gravada no servidor. Total: " + x.corpo.total + ".");
  }).catch(function(e){
    const lista = JSON.parse(localStorage.getItem(STORE_KEY) || "[]");
    const reg = { respondente: payload.respondente || ("anon-" + Date.now()), data_hora: new Date().toISOString() };
    for (const k in r) reg[k] = r[k];
    lista.push(reg);
    localStorage.setItem(STORE_KEY, JSON.stringify(lista));
    form.reset();
    atualizarProgresso();
    status("Servidor indisponível (" + e.message + "). Resposta salva no navegador; use 'Baixar CSV'.");
  }).finally(function(){ btn.disabled = false; });
});

document.getElementById("exportar").addEventListener("click", function(){
  const lista = JSON.parse(localStorage.getItem(STORE_KEY) || "[]");
  if (lista.length) { baixarCSVLocal(); return; }
  window.location.href = "/api/export";
});

form.addEventListener("change", atualizarProgresso);
atualizarProgresso();
</script>
</body>
</html>
```

### `questionario/server.py` (back)

```python
#!/usr/bin/env python3
"""
Backend do Questionario - Ecossistema Rio Doce Genesis 2026.

Python 3 puro (biblioteca padrao). Sem dependencias, sem custo.

Uso:
    python3 server.py            # porta 8000
    python3 server.py 8080       # porta customizada

Rotas:
    GET  /                  -> serve index.html
    POST /api/respostas     -> recebe JSON {respondente, Q01..Q16} e grava em respostas.csv
    GET  /api/export        -> baixa o CSV completo
    GET  /api/respostas     -> devolve as respostas como JSON

CSV: respostas.csv (mesma pasta), colunas respondente,data_hora,Q01..Q16 (inteiros 1-6)
"""
import csv
import json
import os
import sys
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "respostas.csv")
INDEX_PATH = os.path.join(BASE_DIR, "index.html")

PERGUNTAS = ["Q%02d" % i for i in range(1, 17)]
COLUNAS = ["respondente", "data_hora"] + PERGUNTAS
ESCALA_MIN, ESCALA_MAX = 1, 6


def contar():
    if not os.path.exists(CSV_PATH):
        return 0
    with open(CSV_PATH, newline="", encoding="utf-8-sig") as f:
        return max(0, sum(1 for _ in f) - 1)


def validar(payload):
    if not isinstance(payload, dict):
        return None, "corpo deve ser um objeto JSON"
    reg = {
        "respondente": str(payload.get("respondente") or "anon-%d" % datetime.now(timezone.utc).timestamp())[:80],
        "data_hora": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    for q in PERGUNTAS:
        v = payload.get(q)
        if isinstance(v, bool) or not isinstance(v, int):
            return None, "%s deve ser inteiro (recebi %r)" % (q, v)
        if not (ESCALA_MIN <= v <= ESCALA_MAX):
            return None, "%s=%s fora da escala %d-%d" % (q, v, ESCALA_MIN, ESCALA_MAX)
        reg[q] = v
    return reg, None


def gravar_csv(reg):
    existe = os.path.exists(CSV_PATH)
    with open(CSV_PATH, "a", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=COLUNAS)
        if not existe:
            w.writeheader()
        w.writerow(reg)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))

    def _send(self, code, body, content_type):
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _json(self, code, obj):
        self._send(code, json.dumps(obj, ensure_ascii=False).encode("utf-8"),
                   "application/json; charset=utf-8")

    def do_GET(self):
        caminho = self.path.split("?")[0]
        if caminho in ("/", "/index.html"):
            try:
                with open(INDEX_PATH, "rb") as f:
                    body = f.read()
            except FileNotFoundError:
                self._json(404, {"erro": "index.html nao encontrado na mesma pasta"})
                return
            self._send(200, body, "text/html; charset=utf-8")
        elif caminho == "/api/export":
            if not os.path.exists(CSV_PATH):
                self._json(404, {"erro": "nenhuma resposta coletada ainda"})
                return
            with open(CSV_PATH, "rb") as f:
                body = f.read()
            self.send_response(200)
            self.send_header("Content-Type", "text/csv; charset=utf-8")
            self.send_header("Content-Disposition",
                             'attachment; filename="questionario-rio-doce-genesis-2026.csv"')
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif caminho == "/api/respostas":
            if not os.path.exists(CSV_PATH):
                self._json(200, {"total": 0, "respostas": []})
                return
            with open(CSV_PATH, newline="", encoding="utf-8-sig") as f:
                linhas = list(csv.DictReader(f))
            for l in linhas:
                for q in PERGUNTAS:
                    l[q] = int(l[q])
            self._json(200, {"total": len(linhas), "respostas": linhas})
        else:
            self._json(404, {"erro": "rota desconhecida"})

    def do_POST(self):
        if self.path.split("?")[0] != "/api/respostas":
            self._json(404, {"erro": "rota desconhecida"})
            return
        try:
            tamanho = int(self.headers.get("Content-Length", 0))
        except ValueError:
            tamanho = 0
        if tamanho <= 0 or tamanho > 100000:
            self._json(400, {"erro": "corpo vazio ou grande demais"})
            return
        try:
            payload = json.loads(self.rfile.read(tamanho).decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            self._json(400, {"erro": "JSON invalido"})
            return
        reg, erro = validar(payload)
        if erro:
            self._json(422, {"erro": erro})
            return
        try:
            gravar_csv(reg)
        except OSError as e:
            self._json(500, {"erro": "falha ao gravar CSV: %s" % e})
            return
        self._json(201, {"ok": True, "total": contar(), "respondente": reg["respondente"]})


if __name__ == "__main__":
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    print("Questionario no ar: http://localhost:%d" % porta)
    print("CSV: %s" % CSV_PATH)
    print("Ctrl+C para parar.")
    ThreadingHTTPServer(("0.0.0.0", porta), Handler).serve_forever()
```

### Como funciona

1. `python3 server.py` sobe o site em `http://localhost:8000` e serve o `index.html`.
2. O front valida as 16 respostas (inteiros 1–6) e faz `POST /api/respostas`.
3. O back valida de novo (defesa em profundidade), grava uma linha em `respostas.csv` com `utf-8-sig` (BOM) e devolve o total.
4. `GET /api/export` baixa o CSV; `GET /api/respostas` devolve JSON.
5. Se o servidor estiver fora do ar, o front cai no modo offline (localStorage + CSV local) — nada é perdido.

**Nota [VERIFICADO]:** o código não foi executado neste ambiente (sem shell nesta sessão); foi revisado manualmente. Rode `python3 server.py` e faça um envio de teste antes de aplicar.



---

# Protótipo — Site de dados do Relatório 2 (2026-12-04)

> Substitui, para efeito de validação visual, as versões anteriores de "app web" descritas acima. O protótipo está em `site/index.html` (arquivo único, sem back-end, dados embutidos em JS).

## Objetivo do protótipo

Permitir que o dono avalie **aparência, organização e utilidade** antes de evoluir para plataforma. Não é produto final: não há coleta automática, banco nem autenticação.

## Estrutura de informação

- **Controle principal:** dropdown de região — `Microrregião Rio Doce (conjunto)` + os 6 municípios.
- **Abas (10):** Visão geral · População · PIB · Empresas · Emprego · Perfil relativo · Ecossistema · Potencial · Desafios · Fontes.
- **Conteúdo derivado exclusivamente de `docs/relatorio-2.md`**, com fonte e ressalva metodológica em cada bloco.
- Quando a região é a microrregião, as abas mostram o agregado e a **tabela comparativa dos seis municípios**.
- Ressalvas preservadas do relatório: diagnóstico documental preliminar; "não identificado" ≠ inexistência; RAIS de João Neiva e Linhares com divergência entre painéis; erro de digitação da Tabela 5 (Sooretama) tratado como 19,5.

## Personas atendidas por este protótipo

| Persona | Uso principal | O que precisa ver |
|---|---|---|
| Gestor público municipal (prefeitura/Sala do Empreendedor) | Comparar seu município com os demais | População, PIB, CNPJ, emprego, atores e lacunas |
| Coordenação do Gênesis / Ifes / FAPES | Priorizar ações e cobertura | Potencial, desafios, indicadores mínimos |
| Jornalista / pesquisador | Contextualizar pauta ou estudo | Números com fonte, data e ressalva |
| Cidadão / empreendedor | Entender o ecossistema local | Visão geral em linguagem simples e atores |

## Backlog desta entrega (recorte)

| ID | História | Critério de aceite | MoSCoW | Fase |
|---|---|---|---|---|
| S01 | Como gestor, quero selecionar a região para ver só os dados dela | Ao trocar o dropdown, todos os KPIs, textos e tabelas refletem a região escolhida, sem recarregar | Must | Protótipo |
| S02 | Como gestor, quero comparar meu município com os seis | Aba "Perfil relativo" exibe a Tabela 5 completa, com o município destacado no contexto | Must | Protótipo |
| S03 | Como jornalista, quero saber a fonte de cada número | Todo bloco de dados tem fonte e nota metodológica visível | Must | Protótipo |
| S04 | Como coordenador, quero ver atores e lacunas por município | Aba "Ecossistema" lista atores e a lacuna crítica; Rio Bananal exibe "lacuna de evidência" | Must | Protótipo |
| S05 | Como usuário de leitor de tela, quero navegar por abas | Tablist com `aria-selected`, setas/Home/End e painel rotulado | Should | Protótipo |
| S06 | Como usuário mobile, quero ler sem rolagem horizontal da página | Layout responsivo até 390 px; tabelas rolam dentro do próprio contêiner | Should | Protótipo |
| S07 | Como pesquisador, quero baixar os dados | Exportação CSV/JSON dos indicadores | Could | v2 |
| S08 | Como gestor, quero dados atualizados automaticamente | Coleta agendada e data de atualização visível | Could | v2 |

## Métricas de sucesso do protótipo

1. O dono consegue responder, sem ajuda, "qual o PIB e a lacuna do meu município" em < 60 s.
2. 100% dos números exibidos rastreáveis a uma tabela/seção do Relatório 2.
3. Nenhuma afirmação além do que o relatório sustenta (checagem editorial).
4. Navegação completa por teclado e leitura correta em 390 px.

## Decisões

- [VERIFICADO] Protótipo testado com Chromium via Playwright: 7 regiões × 10 abas sem erro de console, sem painel vazio; abas sem overflow em 1280 px; 1 único `aria-selected=true`.
- Dados embutidos em JS (não buscam API) para o protótipo rodar por `file://` e poder ser enviado por arquivo.
- Nenhum backend nesta fase; a evolução para dados reais é dos agentes `dados` e `backend`.

---

# Rodada 3 — Feedback do dono (2026-12-04)

## O que mudou no protótipo

| Item | Antes | Agora |
|---|---|---|
| Lista de atores | Incluía ação ("empreendedorismo feminino") e placeholder ("Oferta local de apoio") | Somente organizações, programas e iniciativas **citados nominalmente no Relatório 2**; Rio Bananal exibe lacuna explícita |
| Comparação | Tabela 5 apenas | Aba **Comparativo**: 4 gráficos de barras (população, PIB, CNPJ, RAIS), posição do município (1º–6º), Tabela 5 e destaque da linha selecionada nas tabelas |
| Atualização | Estática | Especificada em `docs/atualizacao-semestral.md` (fase seguinte) |

## Backlog atualizado

| ID | História | Critério de aceite | MoSCoW | Fase |
|---|---|---|---|---|
| S10 | Como leitor, quero ver apenas atores citados no documento | Nenhum ator sem correspondência nominal no Relatório 2; Rio Bananal mostra "nenhum ator identificado nominalmente" | Must | ✅ |
| S11 | Como gestor, quero comparar visualmente os seis municípios | Aba Comparativo com barras por indicador e posição do município; aviso de que não é ranking de qualidade | Must | ✅ |
| S12 | Como leitor, quero saber qual linha corresponde à minha região | Linha do município selecionado destacada nas tabelas comparativas | Should | ✅ |
| S13 | Como equipe, quero atualização automática semestral | Bots por fonte, versionamento, diff e aprovação humana antes de publicar | Must | Fase 2 |

## Decisões desta rodada

- A lista de atores é **transcrição nominal** do relatório. Não haverá enriquecimento externo sem aprovação e registro de fonte.
- Comparativo usa **valor absoluto** e posição; o rótulo diz explicitamente que não é ranking de qualidade do ecossistema.
- Correções de bug [VERIFICADO]: barras com largura (span inline) e Tabela 5 repetindo valores em cada célula. Testado em Chromium: 24 barras, 7 células por linha, 7 regiões × 10 abas sem erro.

---

# Rodada 4 — Diagnóstico preliminar (primário × secundário)

**Decisão do dono (alinhada com a direção):** as respostas dos questionários passam a ser a **fonte primária** do projeto. O site deve cruzar esses dados com as bases secundárias já publicadas (IBGE, PIB, CNPJ, RAIS e atores documentados) em uma aba própria: **"Diagnóstico preliminar"**.

## O que a aba entrega

1. **Status da coleta primária:** respostas válidas por instrumento, municípios com coleta, entrevistas e cruzamentos ativos.
2. **Cobertura por município:** A/B/C/D com metas do relatório (B: 10 por município; D: 4–6).
3. **Matriz de cruzamento:** dimensão primária × perguntas × base secundária × o que revela × indicador.
4. **Indicadores do diagnóstico:** seis indicadores com valor "—" até haver coleta; nenhum valor é estimado.
5. **Regras de leitura:** amostra intencional, NS/NA não viram neutro, divergência é achado, sem inferência causal, agregação/consentimento e rastreabilidade.

## Cruzamentos definidos

| Dimensão primária | Perguntas | Base secundária | Indicador |
|---|---|---|---|
| Percepção institucional | A17–A26 | Quadro 2 / camadas | % concordância por dimensão |
| Rede de atores | A13, D02 | Lista nominal do site | Atores citados fora do cadastro |
| Oferta de serviços | A07, A10, A12 | CNPJ, PIB, RAIS, setores | % de cobertura setorial |
| Necessidades dos negócios | B05, B07, B08, B11, B12 | Salas/incubadoras, RAIS, CNPJ | % "não sei onde buscar apoio" |
| Jornada no Gênesis | C03–C09 | Potencial (Quadro 4) | % que avançou de estágio |
| Lacunas declaradas | A27, A28, B07, B13, D05–D09 | Seção 7 / Quadro 2 | % de convergência de lacunas |

## Regras de produto

- Nenhum indicador primário é publicado sem **n por município** e sem data de referência.
- **NS/NA** são reportados separadamente; não entram como nota neutra.
- Divergência entre percepção e dado secundário é **achado**, não erro.
- O cruzamento **não** atribui causalidade ao Gênesis.
- A aba fica em estado "aguardando coleta" até existirem respostas válidas; não usar dados de teste.

## Critérios de aceite

| História | Dado / Quando / Então |
|---|---|
| Abrir a aba | **Dado** qualquer região, **quando** o usuário abre "Diagnóstico preliminar", **então** vê status da coleta, matriz e indicadores |
| Sem dados | **Dado** que não há respostas válidas, **quando** a aba abre, **então** mostra "aguardando coleta" e nenhum número inventado |
| Com dados | **Dado** respostas validadas, **quando** a coleta é consolidada, **então** cada indicador mostra valor, n e fonte primária |
| Fidelidade | **Dado** um cruzamento, **quando** exibido, **então** pergunta e base secundária estão explícitas |

---

# Rodada 5 — Ajustes do diagnóstico (2026-12-04)

Respostas do dono:

1. **Posição da aba:** "Diagnóstico preliminar" passa a ser a **última aba**, depois de Fontes.
2. **Cruzamentos:** ficam **em aberto** — a matriz é referência e pode ser ajustada conforme a análise.
3. **Origem do dado primário:** a análise estatística será feita **externamente em R e SPSS** pelo professor e devolvida consolidada. O site publica o **resultado agregado** (com n e data), não calcula a partir das respostas brutas.
4. **Visão geral:** permanece; não é substituída pelo diagnóstico.
5. **Indicadores:** os seis atuais estão aprovados por agora.

## Impacto

- Aba reposicionada para o fim.
- Texto da aba e regra de leitura passam a declarar a consolidação externa (R/SPSS).
- KPI principal vira "Base primária recebida", com `—` até o professor entregar o consolidado.
- Nenhuma mudança no questionário nem nos dados secundários.

---

# Rodada 6 — Prévia pública de teste (GitHub Pages)

Decisão do dono: publicar os sites para avaliação, **sem domínio próprio**, apenas via GitHub.

## O que foi entregue

- **Landing** com links para os dois sites: `https://joaopedrovl.github.io/SiteGenesis/`
- **Site de dados:** `.../site/` — 11 abas, 7 regiões, diagnóstico por último.
- **Questionários:** `.../questionario/` — 4 instrumentos em **modo demonstração**.
- Deploy automático a cada push em `main` (workflow `Deploy GitHub Pages`).

## Regra de produto para o modo demonstração

| Aspecto | Comportamento no Pages |
|---|---|
| Persistência | `localStorage` do próprio navegador |
| Envio ao servidor | Nenhum |
| Exportação | Download de JSON local |
| Coleta real | Somente com `server.py` rodando localmente (CSV + codebook) |
| Aviso ao usuário | Banner explícito em todas as telas do questionário |

Isso evita que a prévia seja confundida com coleta oficial e mantém o dado de teste fora do repositório.

## Critérios de aceite

| História | Dado / Quando / Então |
|---|---|
| Abrir a prévia | **Dado** o link do Pages, **quando** o avaliador abre, **então** vê landing, site e questionário sem erro |
| Responder na prévia | **Dado** o modo demonstração, **quando** o respondente envia, **então** o dado fica no navegador e pode ser baixado em JSON |
| Publicar mudança | **Dado** um push em `main`, **quando** o workflow roda, **então** a prévia é atualizada |

## Pendências de produto

1. Definir se `docs/` e `.opencode/` permanecem públicos no repositório.
2. Definir o formato do consolidado R/SPSS que preencherá a aba "Diagnóstico preliminar".
3. Escolher o destino dos JSONs de demonstração (descartar ou apoiar teste de usabilidade).
