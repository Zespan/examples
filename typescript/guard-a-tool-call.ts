// Ask Zespan before a risky tool runs, and do not run it when a rule says no.
// Add a guardrail for `issue_payment` in your Zespan project first. Without a rule, every call is allowed.
import { zespan } from "@zespan/sdk";

zespan.init({ apiKey: process.env.ZESPAN_API_KEY!, environment: "development" });

const issuePayment = async (args: { amount: number; currency: string }) => `Paid ${args.amount} ${args.currency}`;

const args = { amount: 1200, currency: "USD" };
const result = await zespan.getClient().checkGuardrails({
  text: "issue a refund",
  phase: "pre",
  toolName: "issue_payment",
  currentToolCall: { name: "issue_payment", args },
  recentToolCalls: [{ toolName: "lookup_order", args: '{"orderId":"A-1001"}' }],
  recentExcludesCurrent: true,
});

if (result.allowed) {
  console.log(await issuePayment(args));
} else {
  const reasons = result.results.map((r) => r.reason).filter(Boolean);
  console.log("Not paid:", reasons.join(", ") || "blocked by a guardrail");
}

await zespan.getClient().flush();
