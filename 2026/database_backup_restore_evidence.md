---
id: hur-2026-database-backup-restore-evidence
status: draft
category: Cloud & DevSecOps
---

# When a database backup is useless

A successful backup job is evidence that a job completed. It is not evidence that your database can be restored before the business runs out of time.

## Define recovery before choosing tools

Recovery point objective describes the amount of data loss the business can tolerate. Recovery time objective describes how long recovery may take. A nightly backup might be acceptable for one application and completely inadequate for another.

PostgreSQL point-in-time recovery combines a suitable base backup with the required write-ahead log sequence. A missing WAL segment can prevent recovery to the desired point. A logical dump has different recovery properties and is not a substitute for the WAL chain.

## Run a restore drill

Use an isolated environment with restricted access to production data. Restore the backup, apply the required logs if applicable, and verify that the database starts. Then test representative application queries, record counts or business invariants.

For a PostgreSQL custom-format logical dump, a preliminary inspection is:

```bash
pg_restore --list backup.dump
```

Listing the archive is not a restore test. Restore into a disposable database using compatible tooling and appropriate credentials; never point an experimental restore at production.

Measure the time spent retrieving the backup, restoring it and validating the application. Include DNS, credentials and application reconnection in the recovery exercise where relevant.

## Protect the recovery path

Keep backup access separate from ordinary application credentials. Use retention and immutability controls appropriate to your threat model. Ensure encryption keys remain recoverable even if the primary environment is unavailable.

The deliverable from a backup drill should be a recovery record: backup identifier, recovery point, elapsed time, validation results and unresolved problems. That is far more useful during an outage than a dashboard full of green backup jobs.

Reference: [PostgreSQL backup and restore](https://www.postgresql.org/docs/current/backup.html).
