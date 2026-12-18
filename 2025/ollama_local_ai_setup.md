# Running Local AI with Ollama

**Date:** 2025 (archive year; exact publication date not assigned)
**Category:** Artificial Intelligence
**Status:** Draft — newly written archive contribution

---

## Introduction

Ollama simplifies downloading and serving supported language models on personal computers. Local execution can reduce reliance on hosted inference, although downloading models and optional integrations may still involve network access.

## Getting started

Install Ollama from its official distribution and select a model appropriate for available RAM or VRAM. For a small initial experiment, run `ollama run llama3.2` and test representative prompts. Use `ollama list` to inspect installed models.

## Practical implementation

The local API normally listens on port 11434. Keep it on loopback unless remote access is explicitly needed; add authentication and TLS through a suitable gateway before exposing it. Monitor memory pressure and model loading time.

## Operational considerations

Compare prompt processing and generation speed across models, and check their licenses before redistribution. Local inference is not automatically private if a connected application exports conversations.

## Further reading

- https://docs.ollama.com/
