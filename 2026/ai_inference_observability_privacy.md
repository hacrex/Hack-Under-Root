---
id: hur-2026-ai-inference-observability-privacy
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- AI Infrastructure
- OpenTelemetry
- Privacy
description: Split first-token latency into queue, retrieval and inference time. Check that prompts and private document names stay out of telemetry.
---

# How to investigate slow AI replies without logging the conversation

A customer asks why the assistant took eight seconds to start replying. Someone suggests saving every prompt for a week. The most useful clue may be available before the model reads a single word.

Give one request a trace ID. Record the transitions between the gateway, retrieval service and model worker. A timeline of those handoffs can answer the timing question without keeping the conversation.

## Choose the clock you want to explain

For an illustrative request, the gateway receives a message at zero, retrieval finishes at 0.4 seconds, the request enters the model queue at 0.5 and a worker picks it up at 7.4. The first token reaches the client at eight seconds.

The model queue accounts for 6.9 seconds. A model twice as fast at preparing the first token could recover only a fraction of the remaining 0.6 seconds. Check concurrent work and available worker slots first.

Now move worker pickup to 0.6 seconds while leaving the first token at eight. Look at prompt length, model loading, input processing and response buffering. Time the first chunk leaving the server as well as the first chunk arriving at the client.

## Decide what survives the request

Use bounded labels such as deployment, workload class and result. Record duration distributions and token counts where the runtime supplies them. A prompt, filename or user identifier makes a poor metric label. Keep high-cardinality trace identifiers in the trace and controlled logs.

Run a synthetic request containing a unique harmless marker. Search your test traces, error logs and exported attributes for that marker. Include a deliberate validation error because exception messages may echo the input even when normal spans omit it.

Finally compare completed requests with the number represented in your timing data. A streaming client that disconnects before the first token may never emit a completion metric. Count those abandoned requests separately. Otherwise the slowest users disappear precisely when you need to understand their experience.

[OpenTelemetry](https://opentelemetry.io/docs/) · [Inference telemetry](https://opentelemetry.io/docs/specs/semconv/gen-ai/)
