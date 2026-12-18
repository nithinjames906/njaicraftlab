#!/usr/bin/env bash
# Step 3 with curl. LLM_BASE_URL defaults to the local server.
set -euo pipefail
BASE="${LLM_BASE_URL:-http://127.0.0.1:8000/v1}"
curl -s "$BASE/chat/completions" \
  -H "Authorization: Bearer $VLLM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "'"${MODEL:-Qwen/Qwen3-8B}"'",
       "messages": [{"role": "user", "content": "Explain vLLM in one line."}]}'
echo
