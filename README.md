# SiteGenesis

Plataforma de dados do ecossistema de empreendedorismo e inovação da
**Microrregião de Planejamento Rio Doce (ES)**, no âmbito do Programa Gênesis 2026.

O site reúne informações dos seis municípios — Aracruz, Ibiraçu, João Neiva,
Linhares, Rio Bananal e Sooretama — organizadas por região e por tema: população,
PIB, empresas, emprego formal, atores do ecossistema, potencial e lacunas.

O diagnóstico combina **dados secundários oficiais** (IBGE, IJSN, RAIS e Mapa de
Empresas) com **dados primários** dos questionários de campo, consolidados
estatisticamente em R e SPSS.

> **Status:** protótipo em avaliação. O conteúdo é um diagnóstico documental
> preliminar, não uma avaliação de impacto. "Não identificado na busca documental"
> não significa inexistência de iniciativas.

## Prévia online (teste)

- Site: https://joaopedrovl.github.io/SiteGenesis/site/
- Questionários: https://joaopedrovl.github.io/SiteGenesis/questionario/ (modo demonstração; as respostas ficam no navegador)

## Rodar localmente

Abra `site/index.html` no navegador ou rode, na raiz do projeto:

```bash
python3 -m http.server
```

e acesse `http://localhost:8000/site/`.

## Dados

Cada indicador exibe fonte e data de referência. Dados primários só são publicados
de forma agregada, com `n` e sem identificação individual. A documentação de
produto e metodologia fica em `docs/`.
