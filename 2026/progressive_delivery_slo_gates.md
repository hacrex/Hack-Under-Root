---
id: hur-2026-progressive-delivery-slo-gates
status: draft
category: Cloud & DevOps
archive_year: 2026
labels:
- Argo Rollouts
- SLOs
- Progressive delivery
description: Calculate how a bad canary disappears inside a healthy fleet average. Decide when to pause, promote or roll back using real request counts.
---

# Can a 1% canary fail while the service stays inside its SLO?

In a sample window, a new release fails eight of its first hundred requests. The service dashboard still shows 99.92% success. If the rollout reads only that dashboard, it's about to give the broken version more traffic.

Keep the service objective in view and give the canary its own measurement.

## Do the arithmetic before writing the gate

Suppose your availability objective is 99.9% over 30 days. During a short test window the stable version serves 9,900 requests without an error. The canary serves 100 and fails eight.

- Across the service, eight of 10,000 requests fail. That's 0.08%.
- On the canary, eight of 100 fail. That's 8%.
- At a 25% share with the same failure rates, expect about 200 failures per 10,000 requests.

That projection assumes the traffic mix stays similar. A short window can't establish compliance for the whole month. It can give you a very good reason to stop increasing exposure.

## Look at the denominator Argo actually receives

Label request counters by revision at the point that observes the outcome. Compare the two revisions over matching windows and routes. If retries happen behind a gateway, count final user outcomes for the SLO and inspect individual attempts separately for diagnosis.

Give an Argo Rollouts analysis a way to distinguish failure, success and insufficient evidence. In a rehearsal, try zero traffic, one success, the eight-error sample and a missing metrics response. Empty results and tiny samples should hold promotion. Allow a clear safety breach to stop the rollout early.

## When the sample never fills

At 100 requests an hour, a 1% share gets about one request per hour. Waiting for a hundred canary requests could take four days. Use representative test traffic or a controlled pilot before widening exposure. Check whether the canary includes the route that changed.

Rehearse routing back to the stable version and reading data written by the new one. Restoring yesterday's traffic weights won't undo an incompatible database migration.

[Argo Rollouts](https://argo-rollouts.readthedocs.io/) · [Analysis runs](https://argo-rollouts.readthedocs.io/en/stable/features/analysis/)
