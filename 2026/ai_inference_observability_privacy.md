# Observability for AI Inference Without Leaking Prompts

**Date:** 2026 (archive year; exact publication date not assigned)
**Category:** Artificial Intelligence
**Status:** Draft — newly written archive contribution

---

## Introduction

AI inference telemetry must explain latency, failures and cost without turning observability systems into repositories of sensitive conversations.

## Architecture and setup

Collect request counts, token counts, queue duration, time to first token and completion latency. Use model and deployment identifiers with bounded cardinality. Keep raw prompts and outputs out of default logs.

## Practical implementation

Propagate trace context through gateways, retrieval services and inference workers. Apply redaction before exporting telemetry and restrict access to any approved diagnostic samples.

## Operational considerations

Monitor telemetry completeness and evaluate performance by workload class. Set retention policies and test that credentials and personal data do not appear in exported events.

## Further reading

- https://opentelemetry.io/docs/
