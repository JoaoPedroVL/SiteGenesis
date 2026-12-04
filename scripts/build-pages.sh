#!/usr/bin/env bash
# Monta a pasta public/ publicada no GitHub Pages.
# Uso: bash scripts/build-pages.sh
set -euo pipefail
cd "$(dirname "$0")/.."

rm -rf public
mkdir -p public/site public/questionario

cp site/index.html public/site/index.html
cp questionario/index.html public/questionario/index.html
cp questionario/schema.json public/questionario/schema.json

cat > public/index.html <<'HTML'
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SiteGenesis — ambiente de teste</title>
<style>
  :root{--bg:#0f172a;--card:#fff;--ink:#16202f;--muted:#5b6b80;--accent:#0e7490;--line:#e2e8f0}
  *{box-sizing:border-box}
  body{margin:0;min-height:100vh;display:grid;place-items:center;background:linear-gradient(135deg,#0f172a 0%,#12304a 55%,#0e7490 130%);color:var(--ink);font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;padding:1.5rem}
  main{max-width:760px;width:100%}
  .tag{color:#a5d8e6;font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;font-weight:700}
  h1{color:#fff;font-size:clamp(1.6rem,5vw,2.3rem);line-height:1.15;margin:.5rem 0 .4rem;letter-spacing:-.02em}
  .lead{color:#d7e6ee;margin:0 0 1.5rem;max-width:620px}
  .grid{display:grid;gap:1rem;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}
  a.card{display:block;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:1.2rem 1.25rem;text-decoration:none;color:inherit;box-shadow:0 10px 30px rgba(15,23,42,.16);transition:transform .15s ease}
  a.card:hover,a.card:focus-visible{transform:translateY(-2px);outline:3px solid #22d3ee;outline-offset:2px}
  a.card strong{display:block;font-size:1.05rem;color:var(--accent);margin-bottom:.25rem}
  a.card span{font-size:.88rem;color:var(--muted)}
  .nota{color:#a5d8e6;font-size:.8rem;margin-top:1.3rem}
</style>
</head>
<body>
<main>
  <div class="tag">Gênesis Rio Doce 2026 · ambiente de teste</div>
  <h1>SiteGenesis</h1>
  <p class="lead">Prévia dos sites, publicada para avaliação. Sem domínio próprio; os dados são um diagnóstico documental preliminar.</p>
  <div class="grid">
    <a class="card" href="site/">
      <strong>Site de dados →</strong>
      <span>População, PIB, empresas, emprego, atores e diagnóstico por município.</span>
    </a>
    <a class="card" href="questionario/">
      <strong>Questionários →</strong>
      <span>Instrumentos A–D. Nesta prévia, as respostas ficam apenas no navegador (modo demonstração).</span>
    </a>
  </div>
  <p class="nota">Publicado automaticamente pelo GitHub Pages a cada push na branch main.</p>
</main>
</body>
</html>
HTML

echo "public/ pronto:"
find public -type f -printf "  %p\n"
