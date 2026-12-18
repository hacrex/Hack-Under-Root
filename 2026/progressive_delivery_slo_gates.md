# Progressive Delivery with SLO-Based Release Gates

**Date:** 2026 (archive year; exact publication date not assigned)
**Category:** Cloud & DevOps
**Status:** Draft — newly written archive contribution

---

## Introduction

A deployment can pass functional tests and still degrade production latency or availability. Progressive delivery limits exposure while collecting evidence about a new version.

## Architecture and setup

Define service-level indicators and establish a stable baseline. Route a small traffic share to the candidate version using a supported delivery controller and compare errors, latency and relevant business metrics.

## Practical implementation

Require sufficient request volume before promotion. Configure rollback thresholds and account for noisy metrics, low traffic and dependencies shared by both versions.

## Operational considerations

Test rollback procedures and ensure database changes remain compatible with both versions. Treat automatic promotion as a policy decision, not a substitute for release ownership.

## Further reading

- https://argo-rollouts.readthedocs.io/
