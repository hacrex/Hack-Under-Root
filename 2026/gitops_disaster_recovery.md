---
id: hur-2026-gitops-disaster-recovery
status: draft
category: Cloud & DevOps
archive_year: 2026
labels:
- GitOps
- Kubernetes
- Disaster Recovery
description: Restore an application into an isolated cluster and check the dependencies a successful reconciliation cannot recover from Git.
---

# GitOps rebuilt the cluster. Where are the orders?

The GitOps dashboard reports every resource in sync. The orders application opens with a cheerful invitation to create the first customer. Yesterday it had thousands.

A controller can recreate a claim for storage. The storage class can satisfy it with a brand-new empty volume. From the controller's point of view the requested object exists. The business cares about what was written to the previous one.

## Separate the rebuild from the restore

Choose a small test application with a database, a queue and a scheduled job. For each dependency, write down where its desired configuration lives and which system holds the current data. Include the credentials needed to read both sources.

Begin a rehearsal with a clean cluster, a dedicated recovery branch or overlay and isolated network destinations. Bootstrap the required controllers and custom resource definitions. Verify that the recovery identity can reach the repository, image registry, secret service and backup catalogue without using the original cluster.

Before starting application writers, restore the database through its supported recovery process. Explicitly associate the application with the recovered storage. Inspect the actual volume identity. A familiar claim name can point at an unfamiliar disk.

## Replay the first minute carefully

Suppose the database copy ends at 11:50 but the queue contains work accepted until noon. A job for an order created at 11:55 may now refer to a missing record. A restored earlier queue can also repeat a notification already delivered.

Keep scheduled tasks and outbound connections disabled while you reconcile the two timelines. Use a fake delivery destination and a known order to verify lookup, update and duplicate handling. Let the application owner compare totals against an independent checkpoint.

Then allow reconciliation to run again in the rehearsal cluster. If it undoes a manual storage correction, capture the intended binding in the recovery configuration.

Record time to first usable order separately from time to first successful sync. The difference is the part of the recovery plan a green GitOps dashboard cannot measure.

[OpenGitOps principles](https://opengitops.dev/)
