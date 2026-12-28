"""A Strands agent with one tool. Zespan records the run, its model calls and its tool call on its own."""
import os

import zespan

zespan.init(api_key=os.environ["ZESPAN_API_KEY"], environment="development")

from strands import Agent, tool
from strands.models.openai import OpenAIModel


@tool
def lookup_order(order_id: str) -> str:
    """Look up an order by ID."""
    return f"Order {order_id}: delivered, 49.99 USD"


model = OpenAIModel(client_args={"api_key": os.environ["OPENAI_API_KEY"]}, model_id="gpt-4o-mini")
agent = Agent(name="SupportAgent", model=model, tools=[lookup_order], callback_handler=None)
print(agent("Where is order ORD-123?"))

zespan.get_client().flush()
