# Step 3: call your server with the standard OpenAI client.  pip install openai
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ.get("LLM_BASE_URL", "http://127.0.0.1:8000/v1"),
    api_key=os.environ["VLLM_API_KEY"],
)
resp = client.chat.completions.create(
    model=os.environ.get("MODEL", "Qwen/Qwen3-8B"),
    messages=[{"role": "user", "content": "Explain vLLM in one line."}],
)
print(resp.choices[0].message.content)
