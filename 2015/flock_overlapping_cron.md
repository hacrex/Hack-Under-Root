---
id: hur-2015-flock-overlapping-cron
status: draft
archive_year: 2015
category: Cloud & DevSecOps
labels:
- Linux
- Cron
description: Choose whether a second cron run should wait or skip, and test the lock without changing a running crontab.
---

# Stop a slow cron job from starting twice with flock

A report runs every five minutes. Most days it takes forty seconds. On the last day of the month it takes twelve minutes.

If every run takes twelve minutes, by 9:10 three copies of the same query can be competing for a very busy database. Moving the job to 9:01 simply moves the pile-up one minute down the road.

If each run rebuilds the same current report, let the first run finish and skip the others. On a single Linux machine, `flock -n` can make that decision before the query starts.

## One slow query, three possible queues

Follow the launches at 9:00, 9:05 and 9:10. Assume the first run finishes at 9:12. For simplicity, give the next two runs just forty seconds each.

| Policy | At 9:05 | At 9:10 | At 9:12 |
|---|---|---|---|
| Start every copy | Second query starts | Third query starts | Oldest result may replace a newer report |
| Wait for the lock | One waiting | Two waiting | One waiting job can begin |
| Skip while busy | Skip | Skip | First report finishes |

The first row hides a particularly awkward bug. The 9:10 report can reach the shared folder at 9:10:40. Then the 9:00 run finishes and overwrites it with figures collected ten minutes earlier. Every command returned success and the numbers went backwards.

Waiting solves the simultaneous write problem. It can still waste time if all queued runs ask the same question about the current moment. Skipping avoids that backlog, but the next chance for a fresh report may be 9:15. Decide what your readers can tolerate.

## Hold the lock with one shell

In a private scratch directory on a local filesystem, open Bash and run these lines. The first shell keeps descriptor 9 open so there's no race against a five-second sleep.

```bash
exec 9>report.lock
flock -n 9
```

In a second terminal, enter that same directory. With util-linux 2.26 you can choose a distinct exit code for a busy lock.

```bash
flock -n -E 75 report.lock echo 'building report'
echo "$?"
```

You should see 75 and no report message. Close the descriptor in the first terminal.

```bash
exec 9>&-
```

Repeat the second terminal's commands. This time you should see the message and a zero, even though the lock file still exists.

## Where the lock belongs

The file gives separate processes a place to meet. The kernel tracks the lock associated with the open file. The shell still has that file open after the short-lived flock command exits, which is why you can walk over to the second terminal at your leisure.

In the scheduled version you can let flock wrap a foreground command directly. An illustrative entry in the report owner's crontab might read as follows, assuming the paths exist and the job owner controls the lock directory.

```text
*/5 * * * * /usr/bin/flock -n -E 75 /srv/reports/run.lock /srv/reports/build
```

An operator who runs the build script by hand without the wrapper can still start a competing copy. Give the team one entry point for both manual and scheduled runs. Keep the build in the foreground so you know when it has actually finished. A background child that inherits the descriptor can hold the lock longer than the parent intended.

## Should a missed run disappear?

For a dashboard refreshed from the latest data, probably. Put the lock around the entire job, including the final rename that makes the report visible. Use an absolute lock path in a directory the job owner controls. Have your wrapper log a skip and reserve exit code 75 so the report program can't accidentally signal the same condition.

For a job that imports one separate file every five minutes, skipping can leave a hole in the accounts. Keep the files queued until the worker acknowledges them.

Don't delete the lock file to clear a busy job. Another process can create a fresh file under that name and lock it while the first job still holds the old one. Now both copies think they have exclusive access.

[util-linux 2.26 flock manual](https://github.com/util-linux/util-linux/blob/v2.26/sys-utils/flock.1#L27)
