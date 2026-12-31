---
id: hur-2025-opentelemetry-trace-correlation
status: draft
category: Cloud & DevOps
archive_year: 2025
labels:
- Observability
- OpenTelemetry
- Distributed Tracing
description: Follow a request through an HTTP service and a queue to distinguish broken context propagation from a missing span export.
---

# Where did the second half of my OpenTelemetry trace go?

An order request takes four seconds. The trace ends after the API publishes a message at 80 milliseconds. In another dashboard, a worker appears to start a completely separate trace for the same order.

Start by asking the worker which context it received. Increasing the sampling rate won't reconnect two traces if nobody passed the relationship across the queue.

## Follow one synthetic order

In a test environment, send a unique fictional order through the normal application. Record the service name, trace ID and span ID at the incoming handler, at message publication and at the consumer. Keep the order marker in a controlled test log. Using every order ID as a metric label creates a growing collection of time series.

For a simple HTTP call, instrumentation injects the active context into outbound headers. The receiver extracts it before starting its server span. Expect a shared trace ID and different span IDs. If the receiving service always starts a new root, check whether a gateway drops `traceparent` or whether instrumentation runs after the server has already started its span.

## A queue adds a choice

The publisher must put context somewhere the message transport preserves. The worker needs to extract it from the same place. Compare the names of the message attributes on both sides without copying payloads or private baggage into logs.

A batch consumer processing twenty unrelated orders may deliberately start a new trace and link to the producer contexts. Inspect span links before calling that arrangement broken. Choosing one arbitrary parent would hide the other nineteen relationships.

If the application's correlated logs carry the expected IDs but the backend shows no worker span, inspect the sampler, exporter queue, collector rejection counters and search interval. A worker that finishes much later can also fall outside a narrow time filter.

Repeat with two orders in quick succession. The worker should carry each order's intended context and release it after processing. Seeing both tasks under the first trace can be more misleading than seeing a gap.

[OpenTelemetry documentation](https://opentelemetry.io/docs/) · [Context propagation](https://opentelemetry.io/docs/concepts/context-propagation/)
