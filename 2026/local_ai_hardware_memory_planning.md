---
id: hur-2026-local-ai-hardware-memory-planning
status: draft
category: Artificial Intelligence
---

# Planning Hardware for Local LLMs

## Introduction

Model weights, KV cache and runtime buffers determine whether a local model fits into memory. Parameter count alone is insufficient for choosing hardware.

## Getting started

Estimate raw weight memory as parameter count multiplied by bits per weight divided by eight. A seven-billion-parameter model at four bits has a theoretical weight floor of about 3.5 GB, before format overhead and runtime allocations.

## Practical implementation

Reserve additional memory for context, concurrent requests and the operating system. Benchmark actual peak memory and tokens per second; CPU offloading may trade speed for capacity.

## Operational considerations

Choose hardware around representative workloads rather than the largest model that can barely load. Compare electricity, cooling and acquisition costs with hosted alternatives.

## Budget for a second request

Suppose your accelerator has 12 GiB available. In a hypothetical measurement, loading the model takes 6 GiB and the runtime uses another 1 GiB. One long conversation consumes 2 GiB of cache. That leaves 3 GiB. A second conversation of the same size would bring the margin down to 1 GiB if each conversation needs its own cache. A larger prompt or temporary allocation could consume that margin.

Test the estimate by recording memory at four points.

1. Start the server with no model loaded.
2. Load the exact model file you plan to deploy.
3. Send a typical long prompt and keep the conversation active.
4. Repeat with a second client while the first is generating.

A runtime may reserve cache at startup, so a flat memory reading during step four deserves another check. Compare response times and queue depth to see whether the requests actually ran together. If one client waits for the other, a successful response tells you little about concurrent capacity.

## Further reading

- https://github.com/ggml-org/llama.cpp
