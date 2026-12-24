---
id: hur-2021-colonial-recovery-dependencies
status: draft
archive_year: 2021
category: Incident response
labels:
- Incident response
- Ransomware
- Business continuity
description: Use a fictional dispatch desk to test recovery after an IT outage. Find the records that must agree before a business can resume accepting orders.
---

# Colonial Pipeline and the recovery test that starts after the server boots

A dispatcher opens a restored order screen at 10 am. It shows a truck waiting at the gate. The driver says the load left an hour ago. Would you issue another dispatch slip?

That is the kind of question worth adding to a ransomware exercise. A working server can give you a very convincing picture of the wrong hour.

## What the May incident established

On 7 May, Colonial Pipeline shut down pipeline operations following a ransomware attack. In their 11 May advisory, CISA and the FBI described ransomware on the company's information technology network. At that point they reported no indication that the ransomware had spread directly to the operational technology network.

The distinction matters when you plan recovery. A business can lose the information it needs to make operating decisions even when equipment on a separate network remains available. The following dispatch exercise is fictional. It makes no claim about Colonial's individual systems or procedures.

## Give the recovery team two clocks

Suppose a distribution office loses access to its order database at 08:30. Its last verified backup covers transactions through 08:00. The recovery team restores the service by 10:00. That's 90 minutes of downtime and a separate 30-minute gap before the outage.

The morning supervisor has paper records for the 90 minutes. Who has the missing half hour?

Give the team three invented orders. Order 41 appears in the backup and has a later departure slip. Order 42 was created at 08:12 and appears only in the warehouse log. Order 43 was cancelled at 08:25 but appears open on the restored screen. A count of open orders can look right because one missing order and one stale order cancel each other out.

Have the dispatcher match each identifier to an independent record. Ask a second person to record which entries can be reconciled and which need confirmation. Leave disputed orders on hold under the organisation's existing procedures.

## Decide when the exercise ends

Time the work through the first new order that the authorised business owner can accept with confidence. If that happens at 11:15, the dispatch desk lost two hours and 45 minutes of normal service. An infrastructure report ending at 10:00 hides 75 minutes of recovery work.

Keep both times. Faster restores will help the first. A tested way to preserve and reconcile transactions will help the second.

[Department of Energy incident timeline](https://www.energy.gov/ceser/colonial-pipeline-cyber-incident) · [CISA and FBI advisory of 11 May](https://www.cisa.gov/sites/default/files/publications/AA21-131A_Darkside_Ransomware.pdf#page=1)
