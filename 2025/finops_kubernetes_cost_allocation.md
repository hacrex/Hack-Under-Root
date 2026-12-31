---
id: hur-2025-finops-kubernetes-cost-allocation
status: draft
category: Cloud & DevOps
archive_year: 2025
description: Reconcile a ₹60,000 cluster bill, split shared services two ways and see why moving costs between teams can look like savings.
labels:
- Kubernetes
- FinOps
- Cloud Costs
---

# Who pays for an idle Kubernetes node? Reconcile the bill before splitting it

A platform team changes the allocation rule on Friday. On Monday the checkout team's Kubernetes cost is ₹4,800 lower. Nobody touched a Deployment. The cloud provider still wants the same amount of money.

You can catch this in a cost review with one question. **Where did the ₹4,800 go?**

## Start with a bill both teams can recognise

Consider a fictional development cluster with one monthly bill of ₹60,000 after discounts. Use one billing period and currency. Assume the team has already assigned each charge to exactly one of these buckets.

- Checkout workloads, including dedicated storage, cost ₹24,000.
- Reporting workloads cost ₹12,000.
- Shared ingress, logging and monitoring cost ₹12,000.
- Unallocated idle node capacity accounts for the remaining ₹12,000.

Shared services are running workloads, even if no product manager wants their name on the logging invoice. Idle capacity is the part the allocation model leaves unused. If a report already includes shared services in its namespace totals, take them out before distributing them again.

In a real cluster, start with a consistent owner label and track changes over the month. A team that took over a namespace yesterday shouldn't inherit the entire previous month's bill because a report looked up today's label.

## Two perfectly balanced invoices

Suppose checkout accounts for 70% of requested CPU-hours across the two teams, while reporting accounts for 30%. Splitting shared costs that way gives checkout ₹8,400 and reporting ₹3,600. The team totals become ₹32,400 and ₹15,600. Leave idle capacity visible as a separate line.

Now use log ingestion volume instead. Checkout sends 30% of the bytes. Reporting sends 70%. The allocation flips. Checkout pays ₹27,600 and reporting pays ₹20,400.

Both reports add up to ₹60,000 once you include idle capacity. Reporting absorbed every rupee of checkout's apparent saving. Log volume might be a good way to divide logging charges. It's a weak explanation for the cost of a shared ingress controller.

## Test a change that could lower the bill

Take one workload whose CPU request appears generous. Compare requests and usage across busy periods, then test a smaller request on a limited rollout. Watch queue times, throttling and any autoscaler based on CPU utilisation relative to requests. Changing the denominator can change the replica count.

Next check the node pool. If the same machines still run for the same hours at the same rate, you've freed capacity. The saving becomes visible when you retire capacity, avoid an expansion or reduce an actual billed charge. Keep enough headroom for maintenance and failures.

At the next review, show the provider total beside the team totals and cost per completed checkout. That makes a change in ownership much harder to mistake for a cheaper service.

[FinOps Framework](https://www.finops.org/framework/) · [OpenCost allocation specification](https://opencost.io/docs/specification/) · [Kubernetes autoscaling](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/)
