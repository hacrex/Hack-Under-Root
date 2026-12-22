---
id: hur-2019-onap-closed-loop
status: draft
archive_year: 2019
category: Telecom
labels:
- Telecom
- ONAP
- Automation
description: Walk through a five-minute scaling delay in a virtual network. Learn which signals should pause a second capacity request and which should trigger review.
---

# When should an ONAP control loop stop adding capacity?

At 10:00 a virtual gateway is busy. At 10:01 it's still busy. If creating a second gateway takes five minutes, how many should the network order before 10:05?

One is a sensible starting point. The difficult part is remembering that order while fresh alarms keep arriving.

## Follow a decision around the loop

ONAP's Dublin release gives network operators a framework for automating work across services. Consider a simplified operator policy for a virtual gateway serving a mobile network. These figures are invented for the exercise.

A collector reports utilisation every minute. Analytics identifies a sustained period above 80 percent. Policy checks which service is affected and whether the operator permits expansion. The orchestrator accepts an order for another instance. Inventory and monitoring should eventually show the new instance carrying traffic.

Each handoff answers a different question. An accepted order means a request exists. A running virtual machine means compute is available. A gateway carrying subscriber traffic means the routing and service configuration have caught up.

## Four extra orders in four minutes

Suppose the first action starts at 10:00. A rule acting on each high reading can submit four additional orders before 10:05. Give the service an outstanding operation record with a request identifier, expected completion time and target capacity. While that action is pending, attach fresh readings to the investigation instead of ordering another instance.

At 10:05 the new gateway reports healthy. The original still shows 92 percent utilisation. Look at the split. If the new one has no sessions, check traffic steering and whether existing sessions stay on the original gateway. More idle gateways won't move a single subscriber.

If both carry traffic near capacity and delay is climbing, the first action may have worked and demand may still justify another. Apply the service's spending and capacity limits before deciding.

## What happens when the reply goes missing?

Reconcile the request ID with the orchestrator and inventory. A blind retry after a timeout can duplicate an order that completed successfully. If the systems disagree, pause automatic expansion and show the operator the last reliable measurement, outstanding action and current session split. An alarm count alone makes a poor handover.

[ONAP Dublin release and automation use cases](https://www.linuxfoundation.org/press/press-release/onap-doubles-down-on-deployments-drives-commercial-activity-across-open-source-networking-stack-with-dublin-release) · [Dublin analytics components](https://docs.onap.org/projects/onap-dcaegen2/en/latest/sections/version_4.0.0.html)
