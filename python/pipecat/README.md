# Pipecat voice bot with Zespan

A small [Pipecat](https://github.com/pipecat-ai/pipecat) voice bot with [Zespan](https://zespan.com), a reliability platform for AI agents. Zespan finds what went wrong in its calls, suggests a fix and helps stop it next time. This example is written and maintained by Zespan.

The bot answers questions about an order. It uses Deepgram for speech-to-text, OpenAI for the model, Cartesia for speech and one tool, `lookup_order`.

## What you see in Zespan

- **Issues**: problems grouped together, with the step where each happened and the likely reason
- **Fixes**: a suggested fix for each open issue. After you mark it fixed, it reopens if the problem comes back
- **Prevention**: guardrails, if you turn them on, check the caller's words before the model and the agent's words before they are spoken
- **Alerts and evaluations** on the same calls
- **One trace per call**: every turn, speech-to-text, model request, tool call and spoken reply

## Install

Needs Python 3.11 or newer. Tested with `pipecat-ai` 1.19.0.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## Set your keys

```bash
export ZESPAN_API_KEY=...
export OPENAI_API_KEY=...
export DEEPGRAM_API_KEY=...
export CARTESIA_API_KEY=...
```

Get the Zespan key from your project at [app.zespan.com](https://app.zespan.com).

## Run

```bash
python bot.py
```

Open `http://localhost:7860/client`, allow the microphone and ask "Where is order DEMO-1?". Then open **Traces** in your Zespan project.

## Guardrails

```bash
export ZESPAN_GUARDRAILS=1
python bot.py
```

The checks use the [guardrails](https://docs.zespan.com/sdk/guardrails) of your project. They fail open by default: a check with no answer in time lets the call go on.

## How it works

`zespan.init()` is the only Zespan code in `bot.py`. It records every `PipelineWorker` made after it. The worker's `name` is the agent name in Zespan.

Realtime (speech-to-speech) services are not recorded yet.

More: [Pipecat in the Zespan docs](https://docs.zespan.com/sdk/integrations/pipecat)

## License

Apache-2.0
