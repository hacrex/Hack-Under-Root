---
id: hur-2026-local-ai-hardware-memory-planning
status: draft
category: Artificial Intelligence
---

# How much memory does a local LLM actually need?

A model that loads successfully is not necessarily a model you can use comfortably. The difference becomes obvious when you feed it a long document or open a second conversation.

Start with the model weights. A 7-billion-parameter model at four bits per parameter has a theoretical weight floor of 3.5 GB (roughly 3.26 GiB). The actual quantized file is larger because it contains additional information such as quantization scales. The runtime also needs memory for computation and attention.

## Context is part of the hardware budget

For a conventional transformer with grouped-query attention, an approximate unquantized KV cache size is:

```text
2 × layers × KV heads × head dimension × bytes per element × tokens
```

Consider a hypothetical model with 32 layers, 8 KV heads, head dimension 128 and a two-byte cache element. At 8,192 tokens the cache alone is 1 GiB. At 32,768 tokens it is 4 GiB. This is an estimate, not a benchmark; cache quantization, sliding-window attention and runtime allocation strategies can change the result.

That is why choosing a GPU based solely on the size of a GGUF download can leave you short of memory.

## Measure before buying hardware

On an NVIDIA Linux system, monitor GPU memory while running your intended model:

```bash
nvidia-smi --query-gpu=memory.total,memory.used,utilization.gpu --format=csv -l 1
```

In another terminal, a recent llama.cpp build can be used to run a local benchmark:

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -ngl 99
```

These are example commands, not results from a tested machine. Check the options against your installed version. The benchmark separates prompt processing from token generation; neither number alone describes interactive latency. Repeat with your real prompt lengths and inspect memory usage under concurrent requests.

If the model does not fit, try a smaller model, a shorter context or partial GPU offloading before buying another card. Offloading to system RAM can make a model usable, but the performance depends on memory bandwidth and the amount of work left on the CPU.

For a personal coding assistant, measure a realistic repository prompt. For a shared inference server, measure simultaneous requests and queue time. Buy for the workload you actually intend to run, not the largest model that can squeeze into VRAM.

References: [llama.cpp](https://github.com/ggml-org/llama.cpp), [NVIDIA SMI documentation](https://docs.nvidia.com/deploy/nvidia-smi/).
