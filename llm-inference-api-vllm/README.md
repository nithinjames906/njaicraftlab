# Deploy an LLM and Expose an Inference API (vLLM)

Companion code for the NJ AI Craft Lab video **["Deploy Your Own LLM API with vLLM"](https://www.youtube.com/watch?v=L_oMm_FgdFI)**.

Run an open-weight model on your own GPU server and call it with the same
code you use for OpenAI: `/v1/chat/completions`, `/v1/models`, streaming and so on.

```
client (curl / OpenAI SDK)
   │  HTTPS + Bearer API key
   ▼
Caddy (TLS, :443)  ──►  vLLM server (:8000, private)  ──►  GPU
```

## What you need

- A Linux machine with an NVIDIA GPU. An 8B model in BF16 needs about 16 GB
  for weights plus room for the KV cache, so use a 24 GB card (L4, A10G,
  RTX 4090) or bigger. For a quick test on a smaller card, use
  `MODEL=Qwen/Qwen3-0.6B`.
- NVIDIA driver installed. For Docker: Docker + NVIDIA Container Toolkit.
- A Hugging Face token (`HF_TOKEN`) if the model is gated.

## Option A: run it directly (quickest)

```bash
export VLLM_API_KEY=sk-change-me     # pick your own long random key
./serve.sh                           # installs vLLM with uv, serves Qwen/Qwen3-8B on 127.0.0.1:8000
```

In a second terminal:

```bash
export VLLM_API_KEY=sk-change-me
./client.sh                          # curl
pip install openai && python client.py   # OpenAI Python SDK
```

## Option B: Docker + HTTPS (production-style)

```bash
cp .env.example .env                 # set DOMAIN, VLLM_API_KEY, HF_TOKEN
# point your DNS A record for DOMAIN at this server, open ports 80/443
docker compose --env-file .env up -d
```

Caddy gets a TLS certificate for your domain automatically and forwards to
vLLM, which is never exposed directly. Call it from anywhere:

```bash
export LLM_BASE_URL=https://llm.example.com/v1
./client.sh
```

## Useful endpoints

| Endpoint | What it is |
|---|---|
| `POST /v1/chat/completions` | Chat API (OpenAI-compatible) |
| `GET /v1/models` | Models being served |
| `GET /health` | Liveness check (no API key needed) |
| `GET /metrics` | Prometheus metrics: requests, tokens/s, KV-cache usage |

## Going further

- Bigger models across several GPUs: `--tensor-parallel-size 2`
- Rotate keys without downtime: `--api-key` accepts several keys
- Never put the raw `:8000` port on the internet; keep it behind the proxy.
