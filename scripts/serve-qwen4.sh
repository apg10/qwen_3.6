#!/usr/bin/env bash
set -euo pipefail
: "${MODEL_PATH:?Set MODEL_PATH to the first UD-Q4_K_M GGUF shard}"
: "${MMPROJ_PATH:?Set MMPROJ_PATH to the matching projector}"
profile=${1:-tuned}
case "$profile" in
 baseline) draft=3; cache=0; share=0; ubatch=256 ;;
 tuned) draft=1; cache=1024; share=0.95; ubatch=512 ;;
 *) printf 'Usage: %s baseline|tuned\n' "$0" >&2; exit 2 ;;
esac
exec "${LLAMA_SERVER:-llama-server}" \
 -m "$MODEL_PATH" --host 127.0.0.1 --port "${PORT:-8094}" --alias qwen4-benchmark \
 -c 102400 -np 1 -t 16 -ngl 99 --n-cpu-moe 38 --fit off --lazy-mode on \
 -b 512 -ub "$ubatch" -fa on -ctk q4_0 -ctv q4_0 --jinja \
 --spec-type draft-mtp --spec-draft-n-max "$draft" \
 --moe-cache-mib "$cache" --moe-cache-cpu-share "$share" \
 --spec-draft-cpu-moe --spec-draft-ngl 99 \
 --override-tensor 'per_layer_token_embd.*=CPU,blk\.40\.ffn_(gate|up|down)_exps\.weight=CPU' \
 --reasoning on --reasoning-format deepseek \
 --chat-template-kwargs '{"reasoning_effort":"high","preserve_thinking":true}' \
 --mmproj "$MMPROJ_PATH" --no-mmproj-offload \
 --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0 --presence-penalty 0 --repeat-penalty 1
