# AI IT Support Agent (TypeScript)

Companion code for the NJ AI Craft Lab video **"How AI Agents Work: Tool Calling in TypeScript"**.

A minimal AI agent: an LLM plus two tools plus one execution loop. Given
*"Check whether my production API server is running."*, the agent:

1. calls `get_server_status`, which returns HTTP 503 (DOWN)
2. calls `get_troubleshooting_guide` for the 503
3. writes a final answer with recommendations

## The loop (agent.ts)

```ts
while (true) {
  const res = await callLLM(messages);                       // think
  messages.push({ role: "assistant", content: res.content });
  if (res.stop_reason !== "tool_use") return res;            // done?
  const results: Anthropic.ToolResultBlockParam[] = [];
  for (const call of toolCalls(res)) {                       // act
    const output = await runTool(call.name, call.input);
    results.push({ type: "tool_result",
      tool_use_id: call.id, content: JSON.stringify(output) });
  }
  messages.push({ role: "user", content: results });         // observe, repeat
}
```

## Run it

Requires Node 18+ and an Anthropic API key.

```bash
npm install
export ANTHROPIC_API_KEY=your-key
npm start
```

`npm run check` type-checks the project.

## Note: the server status is simulated

`ops.ts` returns a fixed HTTP 503 for `production-api` so the demo is reproducible.
Swap `checkHealth` for a real request (e.g. `fetch(`https://${server}/health`)`) to use it for real.

## Files

- `agent.ts`: tool definitions, tool executor, agent loop
- `ops.ts`: mock health check and troubleshooting guides

---
Follow **NJ AI Craft Lab** on YouTube and Instagram. BUILD. UNDERSTAND. DEPLOY.
