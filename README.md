# Zespan examples

Small, runnable examples for [Zespan](https://zespan.com).

Know when your AI agent gets it wrong, even when nothing crashes: a wrong answer, a promise it didn't keep, a tool that quietly failed. Zespan shows you the exact step, why it happened and what to change, and helps you stop it happening again with guardrails and evaluations.

| Example | What it shows |
|---|---|
| [`python/quickstart.py`](python/quickstart.py), [`typescript/quickstart.ts`](typescript/quickstart.ts) | Record an agent run with a tool call and a model call |
| [`python/guard_a_tool_call.py`](python/guard_a_tool_call.py), [`typescript/guard-a-tool-call.ts`](typescript/guard-a-tool-call.ts) | Check a risky tool call before it runs, and stop it when a rule says no |
| [`python/strands_agent.py`](python/strands_agent.py), [`typescript/strands-agent.ts`](typescript/strands-agent.ts) | A [Strands Agents](https://strandsagents.com) agent, recorded with its model calls and tool call |

## Before you start

1. Sign up at [app.zespan.com](https://app.zespan.com) and create a project.
2. Copy the project's API key.
3. Set your keys:

```bash
export ZESPAN_API_KEY=zsp_...
export OPENAI_API_KEY=sk-...
```

## Python

Needs Python 3.10 or newer.

```bash
cd python
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python quickstart.py
python guard_a_tool_call.py

pip install -r requirements-strands.txt
python strands_agent.py
```

## TypeScript

Needs Node.js 22.12 or newer.

```bash
cd typescript
npm install
npm run quickstart
npm run guard
npm run strands
```

Then open your project in Zespan and look at **Traces**.

## More

- [Documentation](https://docs.zespan.com)
- [Quickstart](https://docs.zespan.com/quickstart)
- [Frameworks and providers](https://docs.zespan.com/sdk/integrations/overview)
- [Guardrails](https://docs.zespan.com/sdk/guardrails)

## License

[Apache-2.0](LICENSE)
