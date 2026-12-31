---
id: hur-2026-database-backup-restore-evidence
status: draft
category: Cloud & DevSecOps
archive_year: 2026
labels:
- PostgreSQL
- Backups
- Recovery Testing
description: Test a custom-format dump in an empty database and catch missing roles, extensions and sequence problems before relying on it.
---

# A PostgreSQL dump opens. Can the application actually use the restore?

A backup job finishes every night. The file grows steadily. The team can list every table in the archive. Then a recovery rehearsal stops on a role that existed only on the original cluster.

Listing a custom archive is a good first check. To find out whether it can reopen the application, give it a different PostgreSQL server and a fresh database.

## Establish where you are connected

Use an isolated test cluster with no production integrations or shared credentials. Restore only trusted archives. A restore can execute database code supplied by the source. These illustrative commands assume a separately configured lab connection and a dump called `backup.dump`.

```bash
pg_restore --list backup.dump
psql -d postgres -c 'select current_database(), current_user, inet_server_addr();'
createdb -T template0 recovery_lab
pg_restore --exit-on-error --dbname=recovery_lab backup.dump
```

Check the connection configuration independently before creating anything. A local socket can return a null server address. Use a new database name for each attempt so yesterday's tables cannot hide missing objects.

A single-database dump doesn't recreate every cluster-wide role. Confirm ownership, grants and required extensions. Skipping ownership restoration can be useful for a developer copy, but that test won't establish that production permissions can be recovered.

## Let the normal application role write something

Find a known order that should fall inside the backup window. Compare its total and item count with an independent test record. Then create a new order through the application with outbound jobs disabled. An administrator can read a restored table while the application account lacks access to the sequence that generates the next ID.

Record the last transaction recovered and elapsed time from the start of the exercise. If a 1 am dump is the latest usable copy at noon, a forty-minute restore still leaves eleven hours of possible loss.

When the business needs a point between dumps, rehearse physical backup and WAL recovery separately. A successful logical restore proves a different recovery path.

[PostgreSQL backup methods](https://www.postgresql.org/docs/current/backup.html) · [Restore options](https://www.postgresql.org/docs/current/app-pgrestore.html)
