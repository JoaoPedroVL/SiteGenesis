# Atualização semestral do site — especificação de produto

Status: **fase 2** (só iniciar depois da aprovação do conteúdo pelos membros).
Responsável de produto: agente `produto`. Execução: `coleta` + `backend` + `qa`.

## 1. Objetivo

Manter o site atualizado a cada **6 meses** com bots que coletam as fontes oficiais, comparam com a versão publicada e só publicam após revisão humana. O site nunca deve mostrar um número sem `data_referencia` e `atualizado_em`.

## 2. O que atualiza e com que frequência

| Bloco do site | Indicador | Fonte | Periodicidade da fonte | Ação do bot |
|---|---|---|---|---|
| População | Censo 2022 (fixo) + Estimativa | IBGE | anual | Buscar nova estimativa; manter Censo como histórico |
| PIB | PIB municipal | IBGE/IJSN (SIDRA 5938) | anual, com defasagem | Verificar nova edição; se não houver, registrar "sem novidade" |
| Empresas | Aberturas, baixas, saldo | Mapa de Empresas / Dados no Mapa | contínua | Extração semestral do acumulado do semestre |
| Emprego | Vínculos RAIS | RAIS/MTE (painéis secundários) | anual | Buscar novo ano; manter divergências explicitadas |
| Atores | Lista nominal | Portais municipais, Ifes/Agifes, Sebrae | contínua | Verificar novas menções; **nunca** incluir ator sem link de evidência |
| Potencial / desafios | Leitura editorial | Relatório e validação de campo | semestral | Não automatizar; revisão humana |

## 3. Ciclo do bot (regra comum)

1. **Coletar** e guardar o snapshot bruto com URL, data/hora e hash.
2. **Validar** contra o contrato: 6 municípios, chaves obrigatórias, tipos numéricos, ano de referência.
3. **Comparar** com a última versão publicada e gerar um diff legível.
4. **Alertar** se: zero linhas, variação > 30% em um indicador, município faltante, mudança de layout, ou ano de referência retroceder.
5. **Aguardar aprovação humana** do diff. Nada é publicado automaticamente.
6. **Publicar** com `data_referencia`, `coletado_em` e versão anterior preservada para rollback.

## 4. Critérios de aceite

| História | Dado / Quando / Então |
|---|---|
| Atualização de população | **Dado** que o IBGE publica nova estimativa, **quando** o bot roda, **então** o site mostra o novo valor, a data de referência e mantém o Censo 2022 |
| Falha de coleta | **Dado** que a fonte sai do ar ou muda de layout, **quando** o bot roda, **então** ele falha sem alterar o site e gera alerta para o time |
| Variação suspeita | **Dado** um diff com variação > 30%, **quando** o revisor abre o diff, **então** vê o valor antigo, o novo, a fonte e o snapshot lado a lado |
| Atores | **Dado** um novo ator, **quando** entra na lista, **então** existe link de evidência e município associado |
| Frescor | **Dado** um indicador, **quando** o usuário abre a aba, **então** vê "atualizado em" e "referência" |
| Rollback | **Dado** uma publicação errada, **quando** o time reverte, **então** o site volta à versão anterior em < 10 min |

## 5. Métricas de sucesso da atualização

1. **Frescor:** ≥ 90% dos indicadores com a referência mais recente disponível na fonte.
2. **Confiabilidade:** ≤ 1 ciclo com falha silenciosa (sem alerta) por ano.
3. **Revisão:** 100% dos diffs revisados antes de publicar; tempo mediano de revisão < 1 dia útil.
4. **Rastreabilidade:** 100% dos números com fonte, `data_referencia` e snapshot.
5. **Atores:** 0 atores publicados sem evidência.

## 6. Calendário proposto [SUPOSIÇÃO]

- **Abril:** após publicação da RAIS do ano anterior e revisão do PIB.
- **Outubro:** atualização de CNPJ e revisão de atores/notícias.
- Datas exatas a pactuar com a coordenação do Gênesis.

## 7. Fora de escopo (por agora)

- Publicação automática sem revisão.
- Coleta de dados pessoais ou de folha de pagamento.
- Substituir a pesquisa de campo (questionários/entrevistas).
- Múltiplas frequências (mensal/semanal) antes de o ciclo semestral estar estável.

## 8. Handoff

| Agente | Entrega |
|---|---|
| `coleta` | Ficha de fonte + conector por fonte, com snapshot e detecção de layout |
| `dados` | Contrato dos indicadores, versionamento e regra de deduplicação |
| `backend` | Agendador, armazenamento de versões, diff e endpoint de status |
| `qa` | Testes de falha, alerta e rollback; monitoramento do ciclo |
| `frontend` | Exibir `data_referencia`/`atualizado_em` e aviso de "sem novidade" |
| `juridico` | Revisar termos de uso e robots.txt das fontes |
EOF
echo ok