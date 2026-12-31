---
id: hur-2026-cloud-bill-flat-traffic
status: draft
category: Cloud & DevSecOps
archive_year: 2026
labels:
- FinOps
- Cloud Costs
- Operations
description: Reconcile storage, transfer and compute charges against completed requests and distinguish savings from a change in billing period.
---

# The cloud bill rose 30% on flat traffic. Find the extra $150

The service completed one million requests last month and one million this month. Spend rose from $500 to $650. The engineering team says nothing changed. The billing export says something did.

At that volume the cost per thousand successful requests moved from $0.50 to $0.65. Keep that figure, then put the request counter aside. Storage can grow on a day when nobody visits.

## Rebuild the difference from the bill

Compare equal periods using the same accounts, region filters, currency and cost basis. Account for credits, refunds and upfront commitments consistently. In AWS Cost Explorer, start with the service that changed most and break the increase down by usage type.

Here's a fictional reconciliation.

- Compute rose from $300 to $320.
- Storage rose from $120 to $210.
- Data transfer rose from $80 to $120.

The differences add to $150. Storage explains $90 of it. Before asking developers to reduce CPU use, find out which storage quantity changed.

Suppose the service began retaining an extra 3,000 GB-months of exports at an illustrative $0.03 per GB-month. That accounts for the entire $90. Compare actual billed quantities with the age distribution of objects. A single snapshot of today's bucket size won't reconstruct an entire month of storage.

## What happened to the other $60?

Look at bytes per successful request. A new PDF layout can increase transfer even when the download count stays fixed. Check background transfers and retries too. A failed download can move billable bytes without adding a completed request.

For compute, compare instance-hours and effective rates separately. An idle running machine still consumes hours, and stopping one can leave attached storage on the bill. A commitment can keep spend unchanged after a workload moves.

Ask the owner which exports require retention before changing any lifecycle rule. Model the effect on a sample inventory and wait for a comparable billing window to verify the result. Report the $90 as identified until the billed quantity actually falls.

[FinOps Framework](https://www.finops.org/framework/) · [AWS Cost Explorer](https://docs.aws.amazon.com/cost-management/latest/userguide/ce-what-is.html) · [Cost filters](https://docs.aws.amazon.com/cost-management/latest/userguide/ce-filtering.html)
