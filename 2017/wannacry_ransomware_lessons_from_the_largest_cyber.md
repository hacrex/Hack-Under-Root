---
id: hur-2017-wannacry-continuity
status: draft
archive_year: 2017
category: Business continuity
labels:
- Business continuity
- Windows
- Ransomware
description: Rehearse a service outage with numbered paper receipts and a restored database. Find the duplicate that a successful restore can leave behind.
---

# After WannaCry, can the office finish yesterday's work on paper?

A shop restores its order database at four in the afternoon. The staff clap, the manager rings the owner and somebody starts typing in the paper orders collected since lunch.

By half past four a customer has paid for the same order twice.

That's a fictional shop, but it's a useful place to start a WannaCry rehearsal. Most backup demonstrations finish just as the people at the counter get their hardest job. They have to bring two versions of the afternoon back together.

## A working computer can still lose its service

Microsoft published security bulletin MS17-010 on 14 March. The WannaCry outbreak followed on 12 May. Getting the applicable corrections onto supported Windows machines and confirming their installation is essential work for the administrator.

The October investigation by Britain's National Audit Office also gives the rest of us something to think about. At least 81 of 236 NHS trusts in England were affected. The report describes disruption to appointments and problems determining the full impact on organisations that depended on shared systems.

An office with functioning PCs can still lose access to its booking service, its shared documents or the telephone list it needs to report trouble. Pick one of those dependencies and ask the people who do the work to take you through an afternoon without it.

## Start the clock a little earlier

Use invented customer details, a training database and numbered test slips. Assume the incident team has already arranged a safe, isolated recovery exercise. Nothing in this rehearsal needs malware or a connection to a live payment service.

The last available database copy was taken at 12:00. Staff switched to paper at 12:20. The first question is already uncomfortable. Where are the transactions recorded during those twenty minutes?

| Record | What the team finds |
|---|---|
| 501 | Present in the restored copy and on a reprinted slip |
| 502 | Missing from the copy, present in the approved transaction journal |
| 503 | Paper order marked paid, with no matching payment confirmation yet |
| 504 | Paper order marked cancelled |

Entering every slip creates another 501. Starting from the first handwritten order can lose 502 altogether. For 503, the safe next step is reconciliation through the authorised payment process before anyone requests another payment. Keep the cancellation for 504 visible so the next shift doesn't fulfil it.

## Count exceptions before declaring victory

Give one staff member the restored list and another the numbered slips. Ask them to account for each reference exactly once, including cancellations. Record any unresolved item, its owner and the next check. Compare totals as well as individual references. A duplicate ₹500 payment and a missing ₹500 payment can leave a beautifully balanced total.

Time the rehearsal until the staff can take a fresh test order and explain every outstanding one. If restoring the system took 40 minutes and reconciling the queue took another 90, put 130 minutes in the service recovery notes.

Keep a small supply of blank numbered slips and the approved contact list somewhere staff can reach without the shared drive. Then let the evening shift try the exercise. They may be the only people in the room who know where the spare receipt book is kept.

[Microsoft bulletin MS17-010](https://learn.microsoft.com/en-us/security-updates/securitybulletins/2017/ms17-010) · [National Audit Office investigation](https://www.nao.org.uk/reports/investigation-wannacry-cyber-attack-and-the-nhs/) · [NIST contingency planning guide](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)
