# Running Local LLMs in Production with vLLM and Kubernetes

**Date:** 2026 (archive year; exact publication date not assigned)
**Category:** Artificial Intelligence
**Status:** Draft — newly written archive contribution

---

Serving a language model is different from deploying a conventional HTTP application. Model weights, GPU memory, request length and concurrent decoding all influence capacity. A successful deployment starts with measuring these constraints rather than selecting a replica count by intuition.

## Architecture

Package a compatible open-weight model and inference runtime, such as vLLM, with a pinned version. Store weights in an approved artifact store or persistent volume. Kubernetes schedules GPU workloads using the appropriate device plugin and resource requests. Place authentication, request limits and TLS at the gateway.

## Capacity and performance

Measure time to first token, inter-token latency, output tokens per second, queue depth and GPU memory utilization. Long prompts consume prefill capacity; long outputs occupy decoding capacity. Benchmark a realistic mix of requests instead of relying on a single synthetic prompt.

## Scaling and reliability

Use queue pressure and latency alongside GPU metrics when choosing autoscaling signals. Account for model loading time and GPU availability. Readiness should indicate that the model can serve requests, not merely that the process is running. Drain requests before planned shutdowns and maintain a rollback path.

## Security and cost

Review model licenses, restrict access to weights and avoid logging private prompts by default. Track GPU-hours and useful output throughput. Smaller models, batching and supported quantization may improve economics, but validate output quality before adopting them.

## References

- https://docs.vllm.ai/
- https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/
