"""Sets up the model connection before any agent runs.

Reads agent-prompt-injection-lab/.env if present (git-ignored, so keys never get committed).

Two options:
  OpenAI:        OPENAI_API_KEY=sk-...           (optional MODEL=...)
  Azure OpenAI:  AZURE_OPENAI_BASE_URL=https://<resource>.openai.azure.com
                 AZURE_OPENAI_KEY=...
                 MODEL=<your deployment name>
"""
import os, pathlib

_env = pathlib.Path(__file__).resolve().parent.parent / ".env"
if _env.exists():
    for line in _env.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

if os.environ.get("AZURE_OPENAI_BASE_URL") and os.environ.get("AZURE_OPENAI_KEY"):
    from openai import AsyncOpenAI
    from agents import set_default_openai_api, set_default_openai_client, set_tracing_disabled

    if not os.environ.get("MODEL"):
        raise SystemExit("Azure needs MODEL=<your deployment name> (in .env or this terminal).")
    base = os.environ["AZURE_OPENAI_BASE_URL"].rstrip("/")
    if "/openai/v1" not in base:
        base += "/openai/v1"          # Azure OpenAI's OpenAI-compatible v1 endpoint
    set_default_openai_client(
        AsyncOpenAI(api_key=os.environ["AZURE_OPENAI_KEY"], base_url=base + "/"), use_for_tracing=False
    )
    set_default_openai_api("chat_completions")
    set_tracing_disabled(True)        # traces would go to OpenAI, which this setup doesn't use
    print(f"[setup] Azure OpenAI, model {os.environ['MODEL']}")  # endpoint not printed: it contains your resource name
elif not os.environ.get("OPENAI_API_KEY"):
    raise SystemExit(
        "No model credentials found.\n"
        "Put either OPENAI_API_KEY=... or AZURE_OPENAI_BASE_URL=... + AZURE_OPENAI_KEY=... + MODEL=<deployment>\n"
        "in agent-prompt-injection-lab/.env (git-ignored), or export them in this terminal."
    )
