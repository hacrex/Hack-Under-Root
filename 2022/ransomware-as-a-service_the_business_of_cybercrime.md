---
id: hur-2022-ransomware-restore-budget
status: draft
archive_year: 2022
category: Recovery
labels:
- Recovery
- Backups
- Incident Response
description: Calculate the time left for data transfer after containment and validation, then test a smaller recovery set against the same deadline.
---

# Can you restore the order desk in four hours after ransomware?

Four hours sounds generous when last night's backup finished in forty minutes. Ask the order desk when it can enter the next order and you'll discover how little of that window belongs to the backup software.

Take a fictional distributor with 1.8 TB of order data and a four-hour recovery time objective. Its plan calls for an isolated recovery environment, a clean recovery point and a business owner to approve reopening.

## The transfer gets 150 minutes

Allow 45 minutes to isolate the incident and prepare a trusted destination, then 45 minutes for database recovery and business checks. Assume the steps run in sequence. That leaves 9,000 seconds to move 1,800,000 MB in decimal units. The minimum sustained rate is **200 MB/s**.

A single gigabit link tops out at 125 MB/s before overhead. Even an otherwise idle link would need four hours just to transfer those bytes. Faster disks at the destination won't close the gap.

Measure the bytes that actually cross the wire. Compression may cut that volume, while decompression, small files and database replay can add time elsewhere. Record start and finish times for each stage during an isolated restore exercise.

## Which data opens the counter?

Suppose active orders, inventory and customer records fit in 360 GB. At a measured rate of 80 MB/s that subset takes 75 minutes to copy. With the same preparation and checks the plan now totals 165 minutes.

Have someone enter a test order with external notifications disabled. Verify stock, totals and a cancellation. If pricing depends on an excluded history table, the smaller recovery set isn't usable yet.

Finally ask which paid orders arrived after the chosen clean backup. Restoring quickly doesn't recover that interval. Agree on a reconciliation source and an owner before declaring the desk open. A successful drill ends with a transaction the business can trust.

[NIST contingency planning guide](https://csrc.nist.gov/pubs/sp/800/34/r1/final)
