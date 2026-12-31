---
id: hur-2025-postgresql-backup-pitr-recovery
status: draft
category: Databases
archive_year: 2025
labels:
- PostgreSQL
- Backups
- Disaster Recovery
description: Choose a recovery target around an accidental update, then check both the last good transaction and the first unwanted one.
---

# PostgreSQL point-in-time recovery when two transactions are a second apart

At 10:14:08 a payment commits. At 10:14:09 a batch job marks every outstanding order as cancelled. Restoring the database to 10:14 sounds safe until the cashier asks where the payment went.

A useful recovery target sits between **committed transactions**. The start time of a SQL statement, a dashboard refresh and a commit record can all tell different stories.

## Give a practice database two landmarks

On an isolated PostgreSQL 17 rehearsal system, arrange a known base backup and continuous archiving before the exercise. Use separate committed test transactions to add a receipt and then change its status. Record the transaction identifiers and the times with explicit offsets. Confirm the archive contains the write-ahead log through the second transaction.

Restore the base backup to a separate data directory with the correct PostgreSQL version, required extensions, tablespaces and archive access. Keep clients and outbound jobs isolated. A base backup completed after the unwanted change can't take you back before it.

## Decide which side of the boundary to keep

Suppose the unwanted transaction committed at precisely 10:14:09 UTC on 6 May. These illustrative recovery settings assume the archive restore command and recovery signal are already configured.

```text
recovery_target_time = '2025-05-06 10:14:09+00'
recovery_target_inclusive = off
recovery_target_action = 'pause'
```

Excluding the target matters when a commit lands exactly at that time. If the only evidence is a log rounded to whole seconds, the timestamp may be too coarse. Consider an identified transaction target or a named restore point from before the operation. Configure one target method at a time.

With hot standby available and replay paused at the intended point, check that the receipt exists and its original status survives. Verify the server actually reached the target. Missing log segments or a wrong timeline deserve investigation before any promotion.

Finally reconcile later legitimate payments against an independent record. Rewinding the entire database also leaves later good work behind. Sometimes the safer recovery is to extract a small set of corrected rows from the isolated copy and review them with the application owner.

[PostgreSQL continuous archiving](https://www.postgresql.org/docs/current/continuous-archiving.html) · [Recovery targets](https://www.postgresql.org/docs/17/runtime-config-wal.html)
