// A small support agent: one tool call and one model call, recorded as one agent run.
import { zespan, withAgent } from "@zespan/sdk";
import OpenAI from "openai";

zespan.init({ apiKey: process.env.ZESPAN_API_KEY!, environment: "development" });
const openai = zespan.wrapOpenAI(new OpenAI());

const lookupOrder = async (id: string) => ({ id, status: "delivered", total: 49.99 });

await withAgent(
  {
    name: "SupportAgent",
    role: "specialist",
    tools: [{ name: "lookup_order", description: "Look up an order by ID" }],
  },
  async (agent) => {
    const order = await agent.traceTool("lookup_order", { id: "ORD-123" }, () => lookupOrder("ORD-123"));
    const response = await openai.chat.completions.create({
      model: "gpt-4o-mini",
      messages: [
        { role: "system", content: "You are a helpful support agent." },
        { role: "user", content: `My order: ${JSON.stringify(order)}. Can I still return it?` },
      ],
    });
    console.log(response.choices[0].message.content);
  },
);

await zespan.getClient().flush();
