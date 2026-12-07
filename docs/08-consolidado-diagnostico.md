# 08 — Consolidado do diagnóstico (R/SPSS → site)

## Objetivo

Permitir que o dono publique no site o resultado da análise estatística feita externamente
pelo professor, **sem digitar indicador por indicador** e **sem servidor**.

Fluxo:

```
Questionários respondidos
  → CSV de respostas
  → professor analisa em R/SPSS
  → devolve CSV/XLSX consolidado
  → dono abre a ferramenta de importação, arrasta o arquivo
  → ferramenta valida e baixa `diagnostico.json`
  → dono substitui `site/dados/diagnostico.json` e faz commit/push
  → GitHub Pages publica; a aba "Diagnóstico preliminar" lê o JSON
```

A ferramenta roda 100% no navegador. Nenhum dado é enviado a servidor.

## Arquivo de entrada

Aceita `.csv`, `.xlsx` e `.xls` (primeira aba). O cabeçalho pode estar em qualquer ordem,
com maiúsculas/minúsculas e acentos variados.

### Colunas obrigatórias

| Coluna | Tipo | Regra |
|---|---|---|
| `municipio` | texto | Um dos 6 municípios ou `Microrregião` |
| `indicador` | texto | Um dos 6 indicadores da aba |
| `valor` | número ou `NA` | Percentual ou contagem, conforme o indicador |
| `n` | inteiro | `n > 0` |
| `data_referencia` | data | `AAAA-MM-DD` |
| `fonte_primaria` | texto | Quais instrumentos e `n` originaram o valor |

### Coluna opcional

| Coluna | Tipo | Regra |
|---|---|---|
| `unidade` | texto | `%` ou `n`. Se ausente, o sistema infere |

### Valores aceitos

**Municípios:** Aracruz, Ibiraçu, João Neiva, Linhares, Rio Bananal, Sooretama, Microrregião.
A comparação ignora caixa e acento; a saída usa o nome canônico.

**Indicadores (nomes exatos):**

1. Encaminhamento efetivo
2. Atores invisíveis
3. Cobertura de serviços
4. Empreendedor sem porta de entrada
5. Avanço no Gênesis
6. Convergência de lacunas

### Exemplo

```csv
municipio,indicador,valor,n,data_referencia,fonte_primaria,unidade
Aracruz,Encaminhamento efetivo,78.5,12,2026-06-15,Instrumento A - n=12,%
Aracruz,Atores invisíveis,3,12,2026-06-15,Instrumentos A/D - n=12,n
Ibiraçu,Encaminhamento efetivo,65.2,10,2026-06-15,Instrumento A - n=10,%
Sooretama,Convergência de lacunas,82.1,11,2026-06-15,"Instrumentos A/B/D - n=11",%
Microrregião,Encaminhamento efetivo,71.3,65,2026-06-15,Consolidado regional - n=65,%
```

## Validação

### Erros (bloqueiam a geração do JSON)

- Arquivo vazio ou sem cabeçalho reconhecível.
- Coluna obrigatória ausente.
- Município desconhecido.
- Indicador desconhecido.
- `n` ausente, não inteiro ou `<= 0`.
- `data_referencia` ausente ou inválida.
- `valor` não numérico e diferente de `NA`.
- Duplicata de `municipio + indicador`.

### Avisos (não bloqueiam)

- `fonte_primaria` vazia.
- `valor` fora de 0–100 para indicador percentual.
- Data de referência no futuro.
- Município ou indicador sem nenhuma linha (cobertura incompleta).
- `unidade` diferente de `%` ou `n`.

### Apresentação

- Resumo: linhas lidas, válidas, com erro, com aviso.
- Tabela de prévia com número da linha e status.
- Erros e avisos em lista, com o motivo em linguagem simples.
- Botão "Baixar JSON" só habilita quando não há erro.

## Arquivo de saída

Nome sugerido: `diagnostico.json`. Destino no repositório: `site/dados/diagnostico.json`.

```json
{
  "meta": {
    "fonte": "Consolidação R/SPSS",
    "arquivo": "consolidado.csv",
    "importado_em": "2026-12-04T18:00:00.000Z",
    "registros": 36,
    "municipios": 6,
    "indicadores": 6,
    "data_referencia": "2026-06-15"
  },
  "registros": [
    {
      "municipio": "Aracruz",
      "indicador": "Encaminhamento efetivo",
      "valor": 78.5,
      "n": 12,
      "data_referencia": "2026-06-15",
      "fonte_primaria": "Instrumento A - n=12",
      "unidade": "%"
    }
  ]
}
```

- `valor`: número ou `null` quando a entrada for `NA`.
- `importado_em`: data/hora da importação, em ISO 8601.
- `meta.data_referencia`: a mais recente entre as linhas (ou `null`).

## Comportamento no site

- `site/index.html` busca `dados/diagnostico.json` ao carregar.
- Se o arquivo não existir, estiver vazio ou inválido: mantém o estado "aguardando consolidação"
  e mostra `—`, sem erro visível.
- Para o recorte `Microrregião`, usa a linha `Microrregião`; não agrega nem calcula.
- Para município, usa a linha daquele município.
- Cada indicador exibe: valor formatado, `n`, data de referência e origem "R/SPSS".
- Indicador sem linha para o recorte: `—` com nota "sem consolidado para este recorte".
- Nenhum cálculo estatístico no navegador.

## Regras de produto

- O site **não** lê respostas brutas nem `respostas.jsonl`.
- O JSON é a única fonte da aba de diagnóstico.
- O arquivo consolidado do professor é preservado no repositório? **Não por padrão** (pode conter
  dado sensível). Guardar fora do Git ou em pasta ignorada.
- Publicar apenas agregado, com `n` e data.
- Toda atualização é versionada por commit; rollback = reverter o commit.

## Critérios de aceite

| História | Dado / Quando / Então |
|---|---|
| Importar consolidado | **Dado** um CSV válido, **quando** o dono arrasta o arquivo, **então** vê a prévia e baixa um JSON válido |
| Arquivo inválido | **Dado** um CSV com erro, **quando** importado, **então** o erro é explicado por linha e o JSON não é gerado |
| Publicar | **Dado** o JSON baixado, **quando** substitui `site/dados/diagnostico.json` e faz push, **então** a aba mostra os valores |
| Sem arquivo | **Dado** que o JSON está vazio, **quando** a aba abre, **então** mostra `—` e "aguardando consolidação" |
| Recorte regional | **Dado** o recorte Microrregião, **quando** existe linha `Microrregião`, **então** o valor é exibido sem cálculo |
| Rastreabilidade | **Dado** um indicador exibido, **então** mostra `n`, data e origem |

## Fora do escopo

- Editar valores dentro do site.
- Enviar o arquivo para um servidor.
- Calcular indicadores a partir das respostas.
- Login ou controle de acesso (a ferramenta é pública; o dado publicado é agregado).
