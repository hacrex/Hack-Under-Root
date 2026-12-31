---
id: hur-2025-ollama-local-ai-setup
status: draft
category: Artificial Intelligence
archive_year: 2025
labels:
- Local AI
- Ollama
- APIs
description: Check a local Ollama installation from the application's own environment, then separate loading time, generation speed and answer quality.
---

# Ollama runs in the terminal. Can your application finish a local request?

You can chat with a model in a terminal. Your application prints a JSON parsing error before the answer has finished. Reinstalling the model is a long way round a much smaller problem.

Ollama's generation endpoint can stream a sequence of JSON objects. A client that expects one complete object needs to request that behaviour or consume the stream incrementally.

## Start where the application runs

Install Ollama from its official distribution and choose a model that fits the machine and your licence requirements. For this example run `ollama pull llama3.2` and confirm the tag with `ollama list`. From the same machine and network environment as the local service, try this fictional queue report.

```bash
curl --fail --silent --show-error http://localhost:11434/api/generate \
  -H 'Content-Type: application/json' \
  -d '{"model":"llama3.2","prompt":"Queue depth rose from 2 to 30 in a minute. Give two possible causes.","stream":false}' \
  > answer.json
```

A single JSON response makes the first integration test easy to inspect. If the request works here but the application runs in a separate container, its localhost normally names the container itself. Check the configured backend address and private network path. Keep the local API on loopback for a single-machine setup. Avoid opening it to an entire network to solve a naming mistake.

## Time the second request too

Read the saved result with Python.

```python
import json
with open("answer.json") as f:
    r = json.load(f)
print(r["done"], r["response"])
seconds = r["eval_duration"] / 1e9
if seconds:
    print(round(r["eval_count"] / seconds, 1))
```

For 48 generated tokens over two billion nanoseconds the last line prints 24.0. That excludes model loading and prompt processing. Compare `load_duration` and `total_duration` on consecutive calls before adjusting the application's timeout.

Look at the answer as well. Thirty arrivals and two completions add 28 waiting jobs. A burst of 128 arrivals and 100 completions produces exactly the same change. A useful assistant asks for both counters.

Once that works, turn streaming back on if the interface needs incremental text. Track the final completion marker and test an interrupted connection. A screen full of plausible words can still be an unfinished response.

[Ollama generation API](https://docs.ollama.com/api/generate) · [Ollama documentation](https://docs.ollama.com/)
