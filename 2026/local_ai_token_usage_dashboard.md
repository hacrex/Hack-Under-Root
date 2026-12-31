---
id: hur-2026-local-ai-token-usage-dashboard
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- Local AI
- Observability
- Token usage
description: Design a daily AI usage dashboard that handles retries, broken streams, duplicate events and midnight without keeping private prompts.
---

# Did that AI request use 240 tokens or 440?

A chat window shows one answer. The inference server ran twice. Put a single number labelled “tokens today” on a dashboard and someone will eventually ask why it disagrees with the server.

Give the reader two views. One describes the answer they kept. The other accounts for the work the runtime reported across attempts.

## Follow one broken stream

Suppose the first attempt takes 180 input tokens and generates 20 before the connection drops. A retry sends the same prompt and returns 60 tokens. For this example the runtime reports final counts for both.

| Attempt | Input | Output | Total |
| --- | ---: | ---: | ---: |
| Interrupted | 180 | 20 | 200 |
| Delivered | 180 | 60 | 240 |
| Both | 360 | 80 | 440 |

Give the user action a request ID. Give each execution its own attempt ID. Store the provider, runtime, model, timestamps, outcome and counter source with each attempt. A duplicate delivery of the retry's final event should update the same record and leave the total at 440.

Some streams report cumulative counts. If you receive 10, 30 and 60 generated tokens, adding the snapshots gives 100. Check the provider's definition before treating a stream event as an increment.

## Let missing usage stay missing

Lose the first attempt's final event and the defensible display becomes “240 reported, one incomplete attempt”. Put estimates in a separate column. Keep cached input visible when a provider reports it as a subset of input. Counting it again inflates the total.

An attempt finishing at 00:10 in India belongs to the previous UTC date at 18:40. Store the instant once and group by completion time in the viewer's chosen timezone. Test the daily and weekly charts across that boundary.

Different tokenizers can count the same paragraph differently. For capacity planning, pair the counts with latency and measured GPU time. For a shared dashboard, leave prompts out, make sharing optional and resist turning a long, failed generation into a high score.

[OpenTelemetry GenAI conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/)
