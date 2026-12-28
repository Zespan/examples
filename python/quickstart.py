"""A small support agent: one tool call and one model call, recorded as one agent run."""
import os

import zespan
from zespan import with_agent

zespan.init(api_key=os.environ["ZESPAN_API_KEY"], environment="development")
zespan.patch_openai()

import openai  # noqa: E402  (import after patching)

client = openai.OpenAI()


def lookup_order(order_id: str) -> dict:
    return {"id": order_id, "status": "delivered", "total": 49.99}


with with_agent(
    name="SupportAgent",
    role="specialist",
    tools=[{"name": "lookup_order", "description": "Look up an order by ID"}],
) as agent:
    order = agent.trace_tool("lookup_order", {"id": "ORD-123"}, lambda: lookup_order("ORD-123"))
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful support agent."},
            {"role": "user", "content": f"My order: {order}. Can I still return it?"},
        ],
    )
    print(response.choices[0].message.content)

zespan.get_client().flush()
