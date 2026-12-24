---
id: hur-2022-cloud-audit-retention
status: draft
archive_year: 2022
category: Cloud security
labels:
- Cloud security
- AWS
- Azure
- Audit logs
description: Follow one infrastructure change across cloud audit logs. Check the account, region, subscription and retention window before interpreting an empty search.
---

# How far back can you trace a change across AWS and Azure?

A network rule changed during a migration. Somebody asks about it 95 days later. You open the AWS console, check Azure and get two empty searches.

Write the date of the change beside the earliest date each system can still show. That small calculation can save an afternoon of changing filters.

## Start with one known change

In AWS, CloudTrail Event history provides the past 90 days of management events for the selected Region. In Azure, the Activity Log retains subscription events for 90 days by default. A change 95 days ago falls outside both of those views. An organisation that sends records elsewhere may have another copy.

Take a more recent, approved change from a test environment. Suppose a teammate edited an AWS security group at 14:20 India time. Look near 08:50 UTC in the account and Region that own the group. Use the resource identifier along with the operation. If you find a role session, keep its session information for comparison with the deployment job.

For the Azure side, start with the subscription containing the network security group. Inspect the operation status and correlation ID. A submission and its completion can appear as separate entries. Counting rows can turn one deployment into several imaginary changes.

## Give the archive a retrieval test

Find a known change older than 90 days and ask the team to retrieve it from the configured log destination. Compare its timestamp and resource ID with the change ticket. If the export started last month, today's working pipeline says very little about last quarter.

For a six-month review requirement, record the first available event date for each account and subscription. Include any gaps during onboarding. Then test whether the incident team can read the retained copy using its normal access.

One more distinction matters. A record of a rule change tells you who changed the configuration. Establishing whether a connection used that rule requires traffic evidence collected for that period. Ask for both while the records still exist.

[AWS CloudTrail Event history](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html) · [Azure Activity Log](https://learn.microsoft.com/en-us/azure/azure-monitor/platform/activity-log)
