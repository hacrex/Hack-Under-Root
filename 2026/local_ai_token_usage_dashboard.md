# Tracking Token Usage Across Local AI Models

**Date:** 2026 (archive year; exact publication date not assigned)
**Category:** Artificial Intelligence
**Status:** Draft — newly written archive contribution

---

## Introduction

Local inference has no universal per-token bill, but token counts help explain workload size, throughput and infrastructure utilization. Different tokenizers can produce different counts for the same text.

## Getting started

Collect input and output token counts from runtime responses where available. Normalize events with timestamp, model, runtime, request identifier and duration. Mark estimated counts separately from reported counts.

## Practical implementation

Aggregate daily and weekly usage, latency and tokens per second. Measure GPU-hours or electricity separately rather than inventing a monetary cost per token. Avoid counting retries twice unless reporting total compute consumption.

## Operational considerations

Store aggregate statistics without retaining prompts by default. Make sharing opt-in and avoid rewarding wasteful generation when designing leaderboards.

## Further reading

- https://opentelemetry.io/docs/specs/semconv/gen-ai/
