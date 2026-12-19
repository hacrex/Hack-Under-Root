---
id: hur-2025-ollama-local-ai-setup
status: draft
category: Artificial Intelligence
---

# Running Local AI with Ollama

## Introduction

Ollama simplifies downloading and serving supported language models on personal computers. Local execution can reduce reliance on hosted inference, although downloading models and optional integrations may still involve network access.

## Getting started

Install Ollama from its official distribution and select a model appropriate for available RAM or VRAM. For a small initial experiment, run `ollama run llama3.2` and test representative prompts. Use `ollama list` to inspect installed models.

## Practical implementation

The local API normally listens on port 11434. Keep it on loopback unless remote access is explicitly needed; add authentication and TLS through a suitable gateway before exposing it. Monitor memory pressure and model loading time.

## Operational considerations

Compare prompt processing and generation speed across models, and check their licenses before redistribution. Local inference is not automatically private if a connected application exports conversations.

## Time a local request

After the model is installed, send a short request from a terminal on the same machine. Use a fictional log line so that you can repeat the test without sharing operational data.

```bash
curl --fail --silent --show-error http://localhost:11434/api/generate \
  -H 'Content-Type: application/json' \
  -d '{"model":"llama3.2","prompt":"Explain this sample: worker queue depth rose from 2 to 30 in one minute. Give two possible causes.","stream":false}'
```

Run the request twice. The first response can include the cost of loading the model. Compare `load_duration` across runs, then divide `eval_count` by `eval_duration` in seconds to estimate generation speed. The API reports durations in nanoseconds. For example, 48 tokens over 2,000,000,000 nanoseconds works out to 24 tokens per second. That figure excludes the time spent loading the model and processing the prompt.

Now read the answer. Does it distinguish a spike in arrivals from a slowdown in processing? A confident assertion about the cause would go beyond the evidence in this log.

[Ollama response fields](https://docs.ollama.com/api/generate)

## Further reading

- https://docs.ollama.com/
