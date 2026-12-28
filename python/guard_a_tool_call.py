"""Ask Zespan before a risky tool runs, and do not run it when a rule says no.

Add a guardrail for `issue_payment` in your Zespan project first. Without a rule, every call is allowed.
"""
import os

import zespan

zespan.init(api_key=os.environ["ZESPAN_API_KEY"], environment="development")


def issue_payment(amount: float, currency: str) -> str:
    return f"Paid {amount} {currency}"


args = {"amount": 1200, "currency": "USD"}
result = zespan.check_guardrails(
    text="issue a refund",
    phase="pre",
    tool_name="issue_payment",
    current_tool_call={"name": "issue_payment", "args": args},
    recent_tool_calls=[{"toolName": "lookup_order", "args": '{"orderId":"A-1001"}'}],
    recent_excludes_current=True,
)

if result["allowed"]:
    print(issue_payment(**args))
else:
    reasons = [r["reason"] for r in result["results"] if r.get("reason")]
    print("Not paid:", ", ".join(reasons) or "blocked by a guardrail")

zespan.get_client().flush()
