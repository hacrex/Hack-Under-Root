---
id: hur-2026-platform-engineering-golden-paths-gitops
status: draft
category: Cloud & DevOps
archive_year: 2026
labels:
- Platform engineering
- Backstage
- GitOps
description: Trace a readiness change from a service template to existing GitOps repositories, then check which workloads actually adopted it.
---

# Your Backstage template changed. Who updates the first 40 services?

A developer creates service 41 and gets a working readiness probe. The other 40 services still route traffic as soon as their containers start. Editing the Backstage template helped everyone who starts tomorrow. Today's on-call engineer is still looking after 40 older deployments.

Decide how a service will receive its second change while you're designing the first.

## Follow the value into Git

Take a small HTTP service. The template asks for an owner, port and health path. A scaffolding action writes deployment files to a repository. A GitOps controller reconciles the declared state in that repository with the cluster.

When the template copies a manifest, the repository owns that copy. Updating the template leaves the controller looking at the same Git revision as before. For a shared chart, check which version each consumer pins and which values it overrides. A new default can be hidden by an old override.

## Start with a service that breaks the assumption

Suppose 28 of those 40 services already answer `/ready`, eight use `/healthz` and four have no suitable endpoint. Adding the same HTTP probe everywhere could take twelve services out of rotation. Even a 200 response deserves a closer look. A page that always says “alive” may open before startup finishes.

Dry-run the template with representative inputs. Inspect the generated manifest and start one disposable service with a deliberate initialisation delay. Watch when it joins the ready endpoints. Confirm a request reaches it only after the delay.

Open small migration changes for existing repositories, preserving each verified path. Give the four services without an endpoint a named owner and a separate task. Keep the previous deployment revision available during rollout.

## Count adoption at the workload

If 36 repositories merge the change but two controllers are paused, at most 34 of the original 40 have adopted it through that rollout. Report the two pending reconciliations separately. Pair time to first deployment with the time it takes to deliver a fix to the oldest service. The latter is the number the on-call engineer needed.

[OpenGitOps](https://opengitops.dev/) · [Backstage](https://backstage.io/docs/overview/what-is-backstage/) · [DORA](https://dora.dev/) · [Template dry runs](https://backstage.io/docs/features/software-templates/dry-run-testing/)
