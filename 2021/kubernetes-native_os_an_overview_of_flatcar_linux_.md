---
id: hur-2021-flatcar-node-drain
status: draft
archive_year: 2021
category: Kubernetes
labels:
- Kubernetes
- Flatcar Linux
- Maintenance
description: Work through a three-replica deployment during a Flatcar reboot. Check the disruption budget, spare capacity and where the replacement Pod can run.
---

# Flatcar has an update ready. Can Kubernetes spare the node?

A Flatcar worker has finished downloading an update. Kubernetes shows three replicas for your checkout application. The maintenance job tries to drain the worker and waits.

Count the replicas that are Ready. That third Pod may be the reason you're still waiting.

## The two halves of the update

Flatcar Container Linux uses two operating system partitions. The update service can prepare the new system on the inactive one while the node keeps running the current version. A reboot makes the switch. That gives you a useful interval to move work off the node.

Kubernetes has a different job. During a normal drain, the eviction API checks whether moving a Pod would take the application below its disruption budget. The update can be ready on disk while the application has no room to lose another replica.

## Three desired, two available

Suppose a Deployment runs one checkout Pod on each of three workers. Its PodDisruptionBudget requires at least two available. Worker A needs the reboot. The Pod on C has just failed its readiness probe.

In a test cluster where this budget already exists, use these read-only queries.

```bash
kubectl -n shop get pods -l app=checkout -o wide
kubectl -n shop get pdb checkout
kubectl -n shop describe pdb checkout
```

With two healthy replicas and two required, expect zero allowed disruptions once the controller has caught up. Evicting A would leave B alone. Find out why C failed its readiness check. If C recovers, the allowance can rise to one.

Now imagine the budget permits A to leave but its replacement stays Pending. A hard rule requires each replica to occupy a different host. A is cordoned, and B and C already have a copy. An extra four gigabytes of memory on B won't create a third eligible host. Check the replacement Pod's scheduling events.

## When can the next worker go?

After A returns, confirm the running OS version, node readiness, scheduling status and the application's healthy replica count. Wait for the disruption allowance to recover before starting the next drain.

Check which component actually authorises the reboot. A disruption budget can hold an eviction request. It can't stop an independent host reboot or a power failure. Give one maintenance process responsibility for the drain and the reboot so the two decisions stay together.

[Flatcar update strategy](https://www.flatcar.org/docs/latest/updates-releases/releases/update-strategies/) · [Kubernetes 1.21 disruption budgets](https://raw.githubusercontent.com/kubernetes/website/release-1.21/content/en/docs/concepts/workloads/pods/disruptions.md)
