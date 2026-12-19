# Batch 01 — ten research briefs

Status: queued for research; these are not completed articles. Check archive overlap before drafting. Use primary sources, distinct examples and fresh editorial review. No invented publication dates.

## 1. Why DNS works on the host but fails inside a container
Compare resolver configuration, Docker embedded DNS and network membership; use getent and docker network inspect.

## 2. What happens when Linux runs out of memory?
Distinguish reclaim, swap, cgroup limits and OOM kills; inspect memory.events and kernel logs.

## 3. Why a Kubernetes readiness probe can pass while users see errors
Trace Service endpoints, ingress routing and application dependencies; distinguish readiness from end-to-end health.

## 4. Terraform state is not a backup of your infrastructure
Explain resource bindings, remote locking, sensitive values and recovery from state loss.

## 5. Why a local LLM gets slower as the conversation grows
Separate prefill and decode, KV cache growth and context limits; propose controlled benchmark.

## 6. How to tell whether your GPU is actually the inference bottleneck
Compare utilization, memory bandwidth, CPU offload and request latency; avoid interpreting utilization alone.

## 7. When a database backup is useless
Explain restore testing, WAL continuity, recovery targets and isolation.

## 8. Why TLS certificates can be valid and connections still fail
Distinguish trust chain, hostname, clock and SNI; use openssl s_client with verification.

## 9. What a container restart cannot fix
Distinguish process crashes, persistent state, dependency failure and resource limits.

## 10. Why a cloud bill grows when traffic stays flat
Investigate idle capacity, storage retention, egress and pricing changes; use allocation and unit cost.
