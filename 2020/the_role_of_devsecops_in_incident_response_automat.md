---
id: hur-2020-patch-rollout-budget
status: draft
archive_year: 2020
category: DevSecOps
labels:
- DevSecOps
- Incident response
- Capacity planning
description: Calculate a patch batch from current traffic and spare capacity. See when a healthy canary still leaves too little room for the next reboot.
---

# How many servers can you patch at once during an incident?

The update is ready. The first server came back cleanly. Can you reboot the next four together?

Take the live request rate and the capacity of the machines that will stay up. Then leave room for one more machine to fail while the update is running.

## Do the arithmetic on a busy minute

Imagine twelve identical application servers. A load test puts the usable limit of each at 100 requests per second while meeting the response-time target. The current peak is 850 requests per second. This example assumes even traffic distribution and no shared bottleneck.

Nine healthy servers can carry 900 requests per second. Keeping another server in reserve means ten must remain available. With twelve healthy, you can take two down at once under those assumptions.

If one machine is already out for repair, the batch falls to one. If demand rises to 950, ten servers are needed just to serve traffic. Add the reserve and all eleven remaining machines have a job. The update still matters. You now need temporary capacity, less incoming work or an explicitly accepted service impact.

## Ask the first server to do real work

Drain one instance through the load balancer, let active work finish and apply the reviewed update. Check the running component's version after the required service restart or reboot. A package inventory can show the new library while a long-running process still has the previous one in memory.

Return a small share of traffic and compare errors, response times and actual request volume with an unchanged peer. A green health check can mask an instance that the load balancer has quietly left out. Make sure a representative transaction completes.

## Put a stop condition into the automation

Recalculate available capacity before **each** batch. Pause if a host fails to return, the error rate climbs or a dependency starts slowing down. Keep the affected machines isolated where the incident plan requires it. Reverting a security fix can restore the original exposure, so agree on containment and recovery with the incident lead before rollout.

Record the machines verified on the new version and the ones still waiting. An incident handover should tell the next operator exactly how many machines they can afford to lose right now.

[NIST guide to enterprise patch management](https://csrc.nist.gov/pubs/sp/800/40/r3/final) · [Google SRE on reliable launches](https://sre.google/sre-book/reliable-product-launches/)
