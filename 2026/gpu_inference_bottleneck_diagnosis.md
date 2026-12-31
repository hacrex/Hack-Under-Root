---
id: hur-2026-gpu-inference-bottleneck-diagnosis
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- GPU
- Inference
- Performance
description: Compare queue delay, first-token time and generation throughput with device samples before buying another accelerator.
---

# Is the GPU slowing down inference, or waiting for work?

A model server takes six seconds to start answering. The GPU chart reads 35%. One engineer asks for a faster card. Another wants to put more requests on this one.

Both proposals depend on what the card was doing during those six seconds. A utilisation sample tells you about activity during an interval. It can't tell you which request owned the work, or whether a particular kernel used the hardware efficiently.

## Build one timeline before changing the hardware

On a test worker with NVIDIA tools, record the request arrival time, end of retrieval, admission to the model worker, first token and final token. Collect device samples over the same period.

```bash
nvidia-smi --query-gpu=timestamp,utilization.gpu,memory.used,memory.total,power.draw --format=csv -l 1
```

Stop the sample after the run. Check the device identifier when multiple GPUs share the host. Some devices or operating modes expose fewer counters. Treat unsupported readings as missing data.

Use a warmed model and fixed input and output lengths. Avoid measuring an accidental cache hit on one configuration and a cold prompt on another.

## Put a number on the missing time

Suppose retrieval ends after 0.3 seconds, the worker picks up the request at 5.4 seconds and the first token appears at six seconds. More than five seconds elapsed before the worker accepted the request. Inspect admission limits, queued batches and unavailable memory before tuning a generation kernel.

Try a single request and then four concurrent requests. If aggregate throughput rises but each user waits longer, the server is trading latency for throughput. Compare both against the service target. If longer prompts alone trigger failures, inspect cache allocation and available device memory.

Watch CPU activity too. Tokenisation, input preparation or offloaded layers can leave gaps between GPU operations. A one-second sample can miss short bursts entirely.

For a controlled replica, use a short profiler capture to locate transfers and gaps between kernels. Compare timings with profiling disabled. The strongest evidence for a hardware upgrade is a repeatable reduction in user wait under the same workload, with the other queues accounted for.

[NVIDIA SMI](https://docs.nvidia.com/deploy/nvidia-smi/) · [Nsight Systems](https://docs.nvidia.com/nsight-systems/)
