---
id: hur-2026-local-ai-hardware-memory-planning
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- Local AI
- Hardware
- Memory Planning
description: Calculate a KV cache budget for two chats, distinguish raw weights from runtime memory and test a GPU with realistic prompts.
---

# Will a 7B local model fit after you add a second conversation?

A four-bit model opens on an 8 GiB card. You paste a long incident report into one chat and start a second conversation for code review. The server slows down or rejects the second request.

The model weights are only one resident of GPU memory. The part that grows with each active conversation can change the buying decision.

## Count the cache one token at a time

Seven billion parameters at four bits each have a theoretical weight floor of 3.5 billion bytes, about 3.26 GiB. Real files include scales, metadata and tensors that may use other precisions. Measure the actual allocation on the target runtime.

For a conventional transformer with grouped-query attention and equal key and value dimensions, estimate the unquantised cache per sequence like this.

```python
layers, kv_heads, head_dim = 32, 8, 128
element_bytes = 2
per_token = 2 * layers * kv_heads * head_dim * element_bytes
for tokens in (8192, 32768):
    print(tokens, per_token * tokens / 2**30)
```

The first factor of two covers keys and values. These hypothetical dimensions give 128 KiB per token. An 8,192-token sequence needs about 1 GiB. At 32,768 tokens it needs 4 GiB.

Two independent 32,768-token sequences would consume roughly 8 GiB of cache alone, before weights and work buffers. Count generated tokens as well as the prompt. Shared prefixes, limited attention windows, cache quantisation and preallocated pools can change the actual footprint.

## Run the workload that breaks the estimate

On an NVIDIA Linux machine, watch device memory while loading your model and submitting the intended requests.

```bash
nvidia-smi --query-gpu=memory.total,memory.used,utilization.gpu --format=csv -l 1
```

A compatible llama.cpp build can provide a starting benchmark.

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -ngl 99
```

Check the build's options and actual layer placement. A short benchmark doesn't simulate two long conversations. Repeat with an actual server, first one active chat and then two. Record time to first token, host memory and any queueing. A flat memory graph can mean the runtime reserved a pool at startup.

If the second chat waits, inspect slot limits as well as free memory. Try a shorter context, a smaller model or partial CPU offloading. Compare the wait your users experience before spending money on more VRAM.

[llama.cpp](https://github.com/ggml-org/llama.cpp) · [NVIDIA SMI](https://docs.nvidia.com/deploy/nvidia-smi/) · [Cache strategies](https://huggingface.co/docs/transformers/kv_cache)
