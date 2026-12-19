---
id: hur-2026-local-llm-long-context-latency
status: draft
category: Artificial Intelligence
---

# Why a local LLM gets slower as the conversation grows

The first question to a local model feels fast. Several turns later, the same machine takes noticeably longer to respond. The conversation itself may be part of the workload.

## Two kinds of work

Inference has a prompt-processing phase, often called prefill, and a generation phase, often called decode. Prefill processes input tokens. Decode produces output tokens sequentially. A longer conversation increases the amount of context the model may need to process and attend to.

A KV cache stores attention keys and values from earlier tokens so they need not be recomputed at every generation step. Its memory footprint generally grows with retained context for conventional attention. Runtime-specific caching, sliding windows and quantization can change that behavior.

## Measure the difference

With a recent llama.cpp build, compare two prompt lengths while holding the model and generated token count constant:

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128
llama-bench -m /path/to/model.gguf -p 4096 -n 128
```

Check your installed version's help. These example commands have not been benchmarked here. Standard prompt-processing and generation tests may run separately; use a combined prompt-plus-generation test or actual server requests to measure decode with populated context.

Record time to first token, output tokens per second and peak memory. Repeat with warm and cold caches separately. Keep sampling settings and GPU offload constant.

## Reduce the right cost

If time to first token is the problem, shorten repeated prompts or use supported prefix caching. If memory pressure is the problem, reduce context or use a supported cache quantization mode. If output generation is slow even with short prompts, investigate model size and hardware bandwidth.

Conversation summarization can reduce context but may discard details. Retrieval can supply relevant passages without retaining the entire history. Neither is a free substitute for testing the quality of the resulting answers.

Reference: [llama.cpp project and benchmark documentation](https://github.com/ggml-org/llama.cpp).
