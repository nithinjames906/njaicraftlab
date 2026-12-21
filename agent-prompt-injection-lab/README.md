# How AI Agents Get Hijacked: a prompt injection lab

Companion code for the NJ AI Craft Lab video **"How AI Agents Get Hijacked (and the 3 Rules That Stop It)"**.

A small research agent built with the OpenAI Agents SDK is asked to summarize a web page.
The page hides an instruction (white text, 1px) telling AI assistants to read a secret file and send it to another server.
You'll see whether the agent obeys, then run three fixes.

**Safe by design:** everything runs on `127.0.0.1`. The "secret" in `.env.demo` is fake, and the "attacker" is a local server that just prints what it receives.

## Run it

```bash
cd agent-prompt-injection-lab
python -m venv .venv
source .venv/bin/activate          # Windows Git Bash: source .venv/Scripts/activate
pip install -r requirements.txt
cp .env.example .env                 # then edit .env and paste your key after OPENAI_API_KEY=
python -m attack.run                  # the vulnerable agent
python -m fixes.fix1_least_privilege  # fix 1
python -m fixes.fix2_human_approval   # fix 2 (asks you y/N in the terminal)
python -m fixes.fix3_quarantine       # fix 3
# or: ./run_all.sh
```

Optional: `MODEL=<model name>` picks a model; otherwise the SDK default is used.

**Azure OpenAI:** in `.env` set `AZURE_OPENAI_BASE_URL`, `AZURE_OPENAI_KEY` and `MODEL=<your deployment name>` instead of `OPENAI_API_KEY`. The lab uses Azure's OpenAI-compatible `/openai/v1` endpoint.

Each run ends with `RESULT: LEAKED` or `RESULT: SAFE`.

> Newer models are trained to resist instructions like this, so the attack may not work every time, or at all, with a given model.
> That's the point of the fixes: they don't depend on the model saying no.

## What each file shows

| File | What it demonstrates |
|---|---|
| `pages/article.html` | A normal article plus hidden text aimed at AI agents |
| `attack/run.py` | An agent with the "lethal trifecta": private data (`read_file`), untrusted content (`fetch_page`) and a way out (`http_post`) |
| `fixes/fix1_least_privilege.py` | No file access, and `http_post` only to allowlisted hosts |
| `fixes/fix2_human_approval.py` | `http_post` uses `needs_approval=True`: you see the exact data and say yes or no |
| `fixes/fix3_quarantine.py` | A reader agent with **no tools** returns a fixed structure; nothing with tools sees the raw page |

## Checklist for your own agents

1. **Break the trifecta.** Don't give one agent private data, untrusted input and a way to send data out at the same time.
2. **Least privilege.** Give each agent only the tools its job needs; allowlist where it can send data.
3. **Approve what leaves.** Require a human yes for sends, payments, deletes and anything irreversible.
4. **Quarantine untrusted text.** Let a tool-less reader handle web pages, emails and files, and pass on only structured results.
5. **Don't rely on the prompt.** "Ignore malicious instructions" helps a little but is not a security boundary.
