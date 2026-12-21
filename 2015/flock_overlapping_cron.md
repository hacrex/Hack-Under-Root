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

At 9:10 you could have three copies of the same query competing for a very busy database. Moving the job to 9:01 simply moves the pile-up one minute down the road.

If each run rebuilds the same current report, let the first run finish and skip the others. On a single Linux machine, `flock -n` can make that decision before the query starts.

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

## Should a missed run disappear?

For a dashboard refreshed from the latest data, probably. Put the lock around the entire job, including the final rename that makes the report visible. Use an absolute lock path in a directory the job owner controls. Have your wrapper log a skip and reserve exit code 75 so the report program can't accidentally signal the same condition.

For a job that imports one separate file every five minutes, skipping can leave a hole in the accounts. Keep the files queued until the worker acknowledges them.

Don't delete the lock file to clear a busy job. Another process can create a fresh file under that name and lock it while the first job still holds the old one. Now both copies think they have exclusive access.

[util-linux 2.26 flock manual](https://github.com/util-linux/util-linux/blob/v2.26/sys-utils/flock.1#L27)
