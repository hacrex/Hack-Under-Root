---
id: hur-2023-ai-alert-triage
status: draft
archive_year: 2023
category: Security
labels:
- Security
- AI
- Operations
description: Evaluate a read-only triage assistant against reviewed alerts using missed escalations, analyst time and evidence quality.
---

# Can an AI assistant triage security alerts without hiding the urgent ones?

An assistant that closes 95 out of 100 alerts sounds like a good deal until you discover that five alerts needed attention and it closed all five. For a first trial, give it a copy of yesterday's queue and no permission to change today's.

## Rebuild the queue as the analyst saw it

Choose a fixed sample of resolved alerts. Remove customer data and secrets. Strip out final disposition, later comments and filenames that reveal how the case ended. Keep only the information available when the alert arrived.

Have two reviewers agree which records required escalation under the policy then in force. Set disputed cases aside for discussion. Ask the assistant for a proposed priority, the supporting event ID and one missing fact that could change its recommendation.

Suppose a lab sample contains 100 alerts, five of them urgent. The assistant escalates eight. Four match the reviewers' urgent list and four are routine. That gives the analyst an eight-item queue with 50% precision. It also leaves **one urgent case among the other 92**. The assistant caught four of five, a recall of 80%.

## Read the missed case before changing a threshold

Did a maintenance note mention the wrong host? Was an essential asset label absent? If the model never received the label, adjusting a confidence cutoff won't recover the lost context. Repair the input and test again on a different week.

Count the minutes it takes to verify cited events, including references that don't exist. A short summary that sends an analyst looking for the wrong record can cost more time than the original alert.

Run the trial alongside the normal queue. Keep the existing escalation route for urgent signals and compare time to human acknowledgement. If summaries help but ranking misses critical work, ship the summaries alone. There's no reason to give both features the same authority.

[NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
