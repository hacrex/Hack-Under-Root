# Planning Hardware for Local LLMs

**Date:** 2026 (archive year; exact publication date not assigned)
**Category:** Artificial Intelligence
**Status:** Draft — newly written archive contribution

---

## Introduction

Model weights, KV cache and runtime buffers determine whether a local model fits into memory. Parameter count alone is insufficient for choosing hardware.

## Getting started

Estimate raw weight memory as parameter count multiplied by bits per weight divided by eight. A seven-billion-parameter model at four bits has a theoretical weight floor of about 3.5 GB, before format overhead and runtime allocations.

## Practical implementation

Reserve additional memory for context, concurrent requests and the operating system. Benchmark actual peak memory and tokens per second; CPU offloading may trade speed for capacity.

## Operational considerations

Choose hardware around representative workloads rather than the largest model that can barely load. Compare electricity, cooling and acquisition costs with hosted alternatives.

## Further reading

- https://github.com/ggml-org/llama.cpp
