---
id: hur-2026-local-llm-long-context-latency
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- Local AI
- llama.cpp
- Performance
description: Separate prompt processing from generation speed with a short and long chat. Check the cost of trimming context before losing important details.
---

# Why a local LLM pauses longer on the tenth question

In a fresh chat the first word arrives almost immediately. Ten questions later the cursor sits there for six seconds, then the answer scrolls past at the usual speed. Time the pause and the typing separately before buying more memory.

## One stopwatch hides two different problems

Imagine two replies of 101 tokens each. The short chat takes half a second to produce the first token and another five seconds to produce the remaining 100. The long chat takes six seconds to start and another five to finish.

Both generate 20 tokens per second after the first token. The extra 5.5 seconds are all up front. Check queue time, model loading and how many prompt tokens the server processed.

A chat client may send the full history on every turn. During prefill the model processes the input. A key/value cache holds attention data so generation can reuse earlier work. Reuse between requests depends on the server and the matching prefix. Editing a system message near the beginning can change how much work is reusable.

## Put the history back in stages

With a local GGUF file and a compatible llama.cpp build, use these example runs to compare prompt processing. Check `llama-bench --help` on your installation.

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128
llama-bench -m /path/to/model.gguf -p 4096 -n 128
```

The standard prompt and generation rows can be separate tests. To measure generation with a full history, replay actual short and long conversations against the same server. Keep the model resident, use one client and hold offload and sampling settings steady. Record cache hits, peak memory and first-token time. Repeat with an identical prefix and then a changed one.

If generation itself slows as history grows, check memory pressure and attention cost. If a shorter prompt fixes the pause, try trimming old turns. Plant a constraint in turn one, such as “use only packages already installed”. Ask for an installation plan at the end. A faster answer that downloads three new packages tells you exactly what the summary lost.

[llama.cpp](https://github.com/ggml-org/llama.cpp) · [KV cache](https://huggingface.co/docs/transformers/kv_cache) · [Benchmark options](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)
