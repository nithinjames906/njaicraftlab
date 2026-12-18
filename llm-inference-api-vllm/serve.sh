#!/usr/bin/env bash
# Step 2: install vLLM and start an OpenAI-compatible server on a GPU machine.
set -euo pipefail

MODEL="${MODEL:-Qwen/Qwen3-8B}"
: "${VLLM_API_KEY:?Set VLLM_API_KEY first, e.g. export VLLM_API_KEY=sk-change-me}"

# 1. environment (Linux + NVIDIA GPU)
uv venv --python 3.12 --seed
source .venv/bin/activate
uv pip install vllm --torch-backend=auto

# 2. serve the model (downloads weights from Hugging Face on first run)
vllm serve "$MODEL" \
  --api-key "$VLLM_API_KEY" \
  --host 127.0.0.1 \
  --port 8000
