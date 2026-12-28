// A Strands agent with one tool. Zespan records the run, its model calls and its tool call on its own.
import { zespan } from "@zespan/sdk";
import { Agent, tool } from "@strands-agents/sdk";
import { OpenAIModel } from "@strands-agents/sdk/models/openai";
import { z } from "zod";

zespan.init({ apiKey: process.env.ZESPAN_API_KEY!, environment: "development" });

const lookupOrder = tool({
  name: "lookup_order",
  description: "Look up an order by ID.",
  inputSchema: z.object({ order_id: z.string() }),
  callback: ({ order_id }) => `Order ${order_id}: delivered, 49.99 USD`,
});

const agent = new Agent({
  name: "SupportAgent",
  model: new OpenAIModel({ api: "chat", modelId: "gpt-4o-mini" }),
  tools: [lookupOrder],
  printer: false,
});
console.log(String(await agent.invoke("Where is order ORD-123?")));

await zespan.getClient().flush();
