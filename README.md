# Zespan examples

Small, runnable examples for [Zespan](https://zespan.com).

**Know when your AI agent gets it wrong, even when nothing crashes.** Zespan is the reliability platform for AI agents. It catches what your agent got wrong when nothing crashed, shows the exact step and why, and drafts the fix.

| Example | What it shows |
|---|---|
| [`python/quickstart.py`](python/quickstart.py), [`typescript/quickstart.ts`](typescript/quickstart.ts) | Record an agent run with a tool call and a model call |
| [`python/guard_a_tool_call.py`](python/guard_a_tool_call.py), [`typescript/guard-a-tool-call.ts`](typescript/guard-a-tool-call.ts) | Check a risky tool call before it runs, and stop it when a rule says no |
| [`python/strands_agent.py`](python/strands_agent.py), [`typescript/strands-agent.ts`](typescript/strands-agent.ts) | A [Strands Agents](https://strandsagents.com) agent, recorded with its model calls and tool call |
| [`python/pipecat/`](python/pipecat) | A [Pipecat](https://github.com/pipecat-ai/pipecat) voice bot with one tool. Find what went wrong in its calls, get a suggested fix, and turn on guardrails |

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
