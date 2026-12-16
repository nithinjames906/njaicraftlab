import Anthropic from "@anthropic-ai/sdk";
import { checkHealth, getGuide } from "./ops.js";

const client = new Anthropic(); // reads ANTHROPIC_API_KEY

// 1. Describe the tools the LLM is allowed to call
const tools: Anthropic.Tool[] = [
  {
    name: "get_server_status",
    description: "Check the health of a server by name",
    input_schema: {
      type: "object",
      properties: { server: { type: "string" } },
      required: ["server"],
    },
  },
  {
    name: "get_troubleshooting_guide",
    description: "Get fix steps for an HTTP status code",
    input_schema: {
      type: "object",
      properties: { status_code: { type: "number" } },
      required: ["status_code"],
    },
  },
];

// 2. TypeScript executes the tool the LLM selected
async function runTool(name: string, input: any) {
  if (name === "get_server_status") return checkHealth(input.server);
  if (name === "get_troubleshooting_guide")
    return getGuide(input.status_code);
  throw new Error(`Unknown tool: ${name}`);
}

// 3. Helpers: one LLM call, and the tool calls it asked for
function callLLM(messages: Anthropic.MessageParam[]) {
  return client.messages.create({
    model: "claude-sonnet-5-5",
    max_tokens: 1024,
    tools,
    messages,
  });
}

function toolCalls(res: Anthropic.Message) {
  return res.content.filter(
    (b): b is Anthropic.ToolUseBlock => b.type === "tool_use",
  );
}

// 4. The agent loop: think -> act -> observe -> repeat
async function runAgent(goal: string) {
  const messages: Anthropic.MessageParam[] = [
    { role: "user", content: goal },
  ];
  while (true) {
    const res = await callLLM(messages);
    messages.push({ role: "assistant", content: res.content });
    if (res.stop_reason !== "tool_use") return res; // done
    const results: Anthropic.ToolResultBlockParam[] = [];
    for (const call of toolCalls(res)) {
      const output = await runTool(call.name, call.input);
      results.push({ type: "tool_result",
        tool_use_id: call.id, content: JSON.stringify(output) });
    }
    messages.push({ role: "user", content: results });
  }
}

const answer = await runAgent(
  "Check whether my production API server is running.",
);
for (const block of answer.content) {
  if (block.type === "text") console.log(block.text);
}
