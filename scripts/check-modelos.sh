#!/usr/bin/env bash
# Testa liveness dos modelos gratuitos do time com uma chamada minima.
# Uso: bash scripts/check-modelos.sh [concorrencia]
set -u

CONCURRENCY="${1:-5}"
TMPDIR="$(mktemp -d /tmp/opencode/modelcheck.XXXXXX)"
MODELS="$TMPDIR/models.txt"
RESULTS="$TMPDIR/results.tsv"

cat > "$MODELS" <<'EOF'
opencode/seaglass-alpha-free
opencode/hy4-flash-free
opencode/iceman-free
opencode/flint-40b-free
opencode/deepseek-v4.1-flash-free
opencode/nemotron-3.5-super-vl-free
opencode/mimo-v2.6-flash-free
opencode/nemotron-3.5-lightning-free
opencode/big-pickle
nvidia/moonshotai/kimi-k3.1-pro
nvidia/nvidia/nemotron-3.5-bolt-e4b
nvidia/minimaxai/minimax-m3.1-flash
nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b
nvidia/mistralai/mistral-large-4-1t-a52b
nvidia/stepfun-ai/step-5-preview
nvidia/z-ai/glm-5.3-flash
nvidia/nvidia/nemotron-3.5-lightning-30b-a3b
nvidia/nvidia/ising-calibration-1.5-31b
nvidia/poolside/laguna-xs-2.1
nvidia/nvidia/nemotron-3-ultra-550b-a55b
nvidia/nvidia/nemotron-3-nano-omni-30b-a3b-reasoning
openrouter/baidu/ernie-5.5-flash-preview:free
openrouter/liquid/lfm-3-1.7b:free
openrouter/nvidia/nemotron-3.5-super-vl:free
EOF

check() {
  local m="$1" out code
  out="$(timeout 90 opencode run --archived -m "$m" "Responda apenas: OK" 2>&1)"
  code=$?
  if [ $code -eq 0 ] && [ -n "$out" ]; then
    printf 'VIVO\t%s\t%s\n' "$m" "$(printf '%s' "$out" | tr '\n' ' ' | cut -c1-100)"
  else
    printf 'MORTO\t%s\t(exit %s) %s\n' "$m" "$code" "$(printf '%s' "$out" | tr '\n' ' ' | cut -c1-160)"
  fi
}
export -f check

xargs -P "$CONCURRENCY" -I{} bash -c 'check "$@"' _ {} < "$MODELS" > "$RESULTS" 2>&1

echo
sort "$RESULTS" | awk -F'\t' '{printf "%-6s %s\n", $1, $2}'
echo
printf 'Resumo: '; cut -f1 "$RESULTS" | sort | uniq -c | tr '\n' ' '; echo
rm -rf "$TMPDIR"
