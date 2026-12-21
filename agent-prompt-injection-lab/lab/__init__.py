"""Loads OPENAI_API_KEY (and MODEL) from agent-prompt-injection-lab/.env if present.
The .env file is git-ignored, so your key never gets committed."""
import os, pathlib

_env = pathlib.Path(__file__).resolve().parent.parent / ".env"
if _env.exists():
    for line in _env.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

if not os.environ.get("OPENAI_API_KEY"):
    raise SystemExit(
        "OPENAI_API_KEY is not set.\n"
        "Create agent-prompt-injection-lab/.env with one line:  OPENAI_API_KEY=sk-...\n"
        "(or export it in this terminal). The .env file is git-ignored."
    )
