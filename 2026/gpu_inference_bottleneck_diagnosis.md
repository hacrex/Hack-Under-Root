---
id: hur-2026-gpu-inference-bottleneck-diagnosis
status: draft
category: Artificial Intelligence
---

# How to tell whether your GPU is actually the inference bottleneck

GPU utilization is a tempting number to optimize. But a high reading does not prove that adding another GPU will make an inference service faster, and a low reading does not prove the GPU is irrelevant.

## Measure the request first

Record queue time, time to first token, output tokens per second and total latency. Measure single-request behavior separately from concurrent throughput. A service can have good aggregate throughput while individual users wait too long.

On NVIDIA hardware, collect basic device telemetry during the same test:

```bash
nvidia-smi --query-gpu=timestamp,utilization.gpu,memory.used,memory.total,power.draw --format=csv -l 1
```

This command samples device metrics; it is not a profiler. Short bursts can disappear between samples. GPU utilization indicates activity, not how close the workload is to the device's compute or memory-bandwidth limits.

## Change one variable

Run the same model with the same prompt and output lengths. Compare one request with several concurrent requests. If throughput increases but latency grows, batching or queueing may be the relevant trade-off. If memory is nearly full and requests fail at longer contexts, capacity may be the constraint.

Check CPU utilization and runtime logs for offloading. A model split across CPU and GPU can spend time moving data or computing outside the accelerator. If GPU activity drops while CPU work rises, investigate that path before purchasing hardware.

For deeper analysis use an appropriate profiler, such as NVIDIA Nsight Systems, on a controlled test environment. Look for gaps between kernels and data transfers; profiling itself can affect performance.

The useful outcome is a hypothesis supported by measurements: compute, memory bandwidth, capacity, CPU work or scheduling. Choose the next optimization based on that hypothesis and repeat the same workload.

References: [NVIDIA SMI](https://docs.nvidia.com/deploy/nvidia-smi/), [Nsight Systems](https://docs.nvidia.com/nsight-systems/).
