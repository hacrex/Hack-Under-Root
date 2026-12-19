---
id: hur-2026-local-ai-token-usage-dashboard
status: draft
category: Artificial Intelligence
---

# Tracking Token Usage Across Local AI Models

## Introduction

Local inference has no universal per-token bill, but token counts help explain workload size, throughput and infrastructure utilization. Different tokenizers can produce different counts for the same text.

## Getting started

Collect input and output token counts from runtime responses where available. Normalize events with timestamp, model, runtime, request identifier and duration. Mark estimated counts separately from reported counts.

## Practical implementation

Aggregate daily and weekly usage, latency and tokens per second. Measure GPU-hours or electricity separately rather than inventing a monetary cost per token. Avoid counting retries twice unless reporting total compute consumption.

## Operational considerations

Store aggregate statistics without retaining prompts by default. Make sharing opt-in and avoid rewarding wasteful generation when designing leaderboards.

## Two questions for the dashboard

A user submits one request. An initial attempt processes 180 input tokens and generates 20 output tokens before a connection drops. A retry processes the same 180 tokens and returns 60 output tokens. Assume the runtime reports counters for both attempts.

| View | Input | Output | Total |
| --- | ---: | ---: | ---: |
| Successful answer | 180 | 60 | 240 |
| Runtime work across both attempts | 360 | 80 | 440 |

Keep a request identifier for the user action and an attempt identifier for each execution. Deduplicate repeated events using the attempt identifier. If the first attempt has no final counters, record it as incomplete and show the known total as a lower bound.

Decide which timezone defines the day before adding streaks. A request made just after midnight in India can still fall on the previous UTC date. Store an absolute timestamp and apply the reporting timezone when grouping events.

## Further reading

- https://opentelemetry.io/docs/specs/semconv/gen-ai/
