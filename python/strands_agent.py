"""Send a Strands agent's own OpenTelemetry traces to Zespan. No Zespan SDK needed."""
import os

from strands import Agent, tool
from strands.models.openai import OpenAIModel
from strands.telemetry import StrandsTelemetry

telemetry = StrandsTelemetry()
telemetry.setup_otlp_exporter(
    endpoint="https://api.zespan.com/v1/traces",
    headers={"x-api-key": os.environ["ZESPAN_API_KEY"]},
)


@tool
def lookup_order(order_id: str) -> str:
    """Look up an order by ID."""
    return f"Order {order_id}: delivered, 49.99 USD"


model = OpenAIModel(client_args={"api_key": os.environ["OPENAI_API_KEY"]}, model_id="gpt-4o-mini")
agent = Agent(name="SupportAgent", model=model, tools=[lookup_order], callback_handler=None)
print(agent("Where is order ORD-123?"))

telemetry.tracer_provider.force_flush()
