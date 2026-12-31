---
id: hur-2026-local-ai-model-routing
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- Local AI
- Model Routing
- Privacy
description: Test a model router with a failed local worker and prove that a confidential request stays within its permitted destinations.
---

# Where should a private prompt go when your local model is down?

The local inference worker is offline for maintenance. A second provider returns an answer within two seconds. The availability dashboard stays green. Where did the customer's payroll question go?

A fallback is a routing decision involving data, cost and reliability. Make the permitted destinations explicit before comparing response times.

## Give the router two different requests

Imagine an internal gateway with a small local model, a larger local model and an external provider approved for public documents. Mark one test request as a public product description and another as restricted payroll material. Use synthetic text in both.

The gateway should derive the data class from the authenticated application and its policy. A sentence inside the prompt shouldn't be able to downgrade the request. Filter the model registry by permitted destination and required capabilities first. Then choose among eligible, healthy deployments.

Suppose the payroll task needs structured output supported only by the larger local model. When that model becomes unavailable, the smaller one may still be healthy and entirely unsuitable. Return a clear retry option or use a bounded internal queue if the application permits waiting.

## Watch the destination, not just the reply

In a test environment, substitute recording endpoints for all three providers. Simulate a timeout on the larger local worker. Inspect the outbound call records. A restricted request should produce no calls to the external recorder, even if the gateway eventually returns an error.

Repeat with the public request. If external fallback is allowed, verify the caller's deadline and cost limit still apply. A three-second timeout multiplied by three attempts can exhaust an eight-second interaction budget before the final provider starts.

Track selected deployment, policy decision, attempt count and elapsed time without storing the prompt. Include any separate embedding or reranking calls in the test. A local final answer can still depend on an earlier remote request.

Keep a way to disable an unhealthy destination across all routes. Then rehearse recovery so a revived worker can take traffic gradually instead of receiving the entire waiting queue at once.

[LiteLLM](https://docs.litellm.ai/) · [Routing concepts](https://docs.litellm.ai/docs/router/learn/concepts)
