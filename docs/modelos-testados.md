# Modelos gratuitos testados (2026-12-03)

Teste real: uma chamada mínima `"Responda apenas: OK"` por modelo, timeout de 90s.
Resultado: **25 vivos**, **4 mortos**, **2 inadequados como chat**. IDs sem `:free` também são gratuitos no gateway.

## Em uso pelos agentes

| Agente | Modelo | Fallback sugerido |
|---|---|---|
| orquestrador | `nvidia/moonshotai/kimi-k3.1-pro` | `nvidia/nvidia/nemotron-3-ultra-550b-a55b` |
| produto | `nvidia/mistralai/mistral-large-4-1t-a52b` | `nvidia/moonshotai/kimi-k3.1-pro` |
| coleta | `nvidia/stepfun-ai/step-5-preview` | `opencode/deepseek-v4.1-flash-free` |
| dados | `nvidia/nvidia/nemotron-3-ultra-550b-a55b` | `nvidia/mistralai/mistral-large-4-1t-a52b` |
| backend | `nvidia/stepfun-ai/step-5-preview` | `opencode/deepseek-v4.1-flash-free` |
| frontend | `nvidia/z-ai/glm-5.3-flash` | `nvidia/minimaxai/minimax-m3.1-flash` |
| juridico | `nvidia/mistralai/mistral-large-4-1t-a52b` | `nvidia/moonshotai/kimi-k3.1-pro` |
| qa | `opencode/deepseek-v4.1-flash-free` | `nvidia/z-ai/glm-5.3-flash` |

## Vivos e utilizáveis (25)

**OpenCode:** `seaglass-alpha-free`, `hy4-flash-free`, `iceman-free`, `flint-40b-free`,
`deepseek-v4.1-flash-free`, `nemotron-3.5-super-vl-free`, `mimo-v2.6-flash-free`,
`nemotron-3.5-lightning-free`, `big-pickle`

**NVIDIA:** `moonshotai/kimi-k3.1-pro`, `nvidia/nemotron-3.5-bolt-e4b`,
`minimaxai/minimax-m3.1-flash`, `nvidia/nemotron-3.5-super-vl-120b-a12b`,
`mistralai/mistral-large-4-1t-a52b`, `stepfun-ai/step-5-preview`, `z-ai/glm-5.3-flash`,
`nvidia/nemotron-3.5-lightning-30b-a3b`, `poolside/laguna-xs-2.1`,
`nvidia/nemotron-3-ultra-550b-a55b`, `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning`,
`nvidia/ising-calibration-1.5-31b`

**OpenRouter:** `baidu/ernie-5.5-flash-preview:free`, `liquid/lfm-3-1.7b:free`,
`nvidia/nemotron-3.5-super-vl:free`

## Mortos / indisponíveis (4)

| Modelo | Erro observado |
|---|---|
| `opencode/tidepool-alpha-free` | Model is unavailable |
| `openrouter/recursive/flint-v1.0:free` | no provider serves this model anymore |
| `nvidia/nvidia/nemotron-3.5-content-safety` | Function not found for account |
| `nvidia/google/google-paligemma` | HTTP 404 |

## Evitar como agente de chat (2)

- `openrouter/scaledown/toolcall:free` — ignora o pedido e tenta escrever arquivos.
- `nvidia/nvidia/riva-translate-4b-instruct-v2` — exige alternância estrita user/assistant.

Para revalidar: `bash scripts/check-modelos.sh` ou `/checar-modelos`.
