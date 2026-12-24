---
id: hur-2023-platform-queue-time
status: draft
archive_year: 2023
category: DevOps
labels:
- DevOps
- Platform Engineering
- Developer Experience
description: Trace a database request through review, provisioning and first use to find the delay a self-service portal should remove.
---

# Your platform builds a database in six minutes. Why do developers wait two days?

A database provisioning job finishes before the engineer's tea gets cold. The request was filed on Tuesday and the first successful connection happens on Thursday. Both numbers end up in different slide decks and both are correct.

If you're building an internal platform, follow a single request past the point where the infrastructure tool turns green.

## Find the first useful connection

Consider a fictional request for a disposable development database. It arrives Tuesday at 10 am. An owner approves it Wednesday at 4 pm. Provisioning finishes six minutes later. The engineer gets the connection details and completes a read-only query Thursday at 10 am.

Elapsed time is 48 hours. Thirty hours went into approval and 17 hours 54 minutes passed after provisioning. Cutting build time in half saves three minutes. Delivering working access as soon as the job finishes could save most of the second wait.

That last interval includes time away from work. Ask when the engineer was ready to connect and when credentials actually became available. A timestamp from a query alone can't distinguish a blocked developer from someone asleep.

## Start with a deliberately narrow service

Offer one database size, synthetic data, an owner and an expiry time. Agree which low-risk requests can use a pre-approved policy. Return the endpoint, an approved way to obtain access and a small connection test in the same workflow. Keep a separate review for sensitive data.

Measure submission to usable access for comparable requests. Report the median, the slowest tenth and how many attempts needed a support ticket. Include abandoned requests in a separate count. A portal that drops difficult cases can make every successful job look faster.

If waiting time falls but teams still open tickets, read the first question in each one. “Which network can reach this endpoint?” is a fairly precise description of the next feature to build.

[CNCF platform white paper announcement](https://www.cncf.io/blog/2023/04/11/announcing-a-white-paper-on-platforms-for-cloud-native-computing/)
