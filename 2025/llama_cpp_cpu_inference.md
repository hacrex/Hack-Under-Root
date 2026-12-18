# llama.cpp: Running Language Models on CPUs and GPUs

**Date:** 2025 (archive year; exact publication date not assigned)
**Category:** Artificial Intelligence
**Status:** Draft — newly written archive contribution

---

## Introduction

A dedicated GPU is not a prerequisite for experimenting with language models. llama.cpp supports efficient inference on several hardware backends and commonly uses GGUF model files.

## Getting started

Build or install a compatible release, obtain a licensed GGUF model and start with a modest context window. A typical invocation is `llama-cli -m model.gguf -p "Explain DNS caching"`. Check the release's help output for supported flags.

## Practical implementation

Benchmark prompt processing and generation separately. GPU layer offloading can improve performance when supported, but context length and KV cache also consume memory. Avoid swapping by choosing a model that fits the machine.

## Operational considerations

Record model quantization, runtime build, thread count and hardware when comparing results. Keep any server endpoint private or behind an authenticated proxy.

## Further reading

- https://github.com/ggml-org/llama.cpp
