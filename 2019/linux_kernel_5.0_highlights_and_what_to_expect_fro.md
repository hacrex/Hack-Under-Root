---
id: hur-2019-linux-5-memory-high
status: draft
archive_year: 2019
category: Linux
labels:
- Linux
- cgroups
- Performance
description: Read memory.high and memory.events in a cgroup v2 lab. Explain why requests stall below the hard limit and how to test the connection.
---

# Linux 5.0 and the slow service that never runs out of memory

A worker has a 1 GiB memory limit. Its graph peaks at 820 MiB. No process dies, yet every morning its queue backs up when the first large report runs.

If your Linux 5.0 machine uses cgroup v2, check whether the worker crosses a second boundary on the way to that gigabyte.

## Two numbers with different jobs

In this example the service manager sets `memory.high` to 768 MiB and `memory.max` to 1 GiB. Above the high boundary, tasks can be slowed down and made to reclaim memory. Think of a report worker that asks for another page and spends time finding memory to give back before it gets on with the report.

The maximum is a harder boundary. If usage cannot be contained there, the cgroup can encounter an out-of-memory condition. A service can spend a miserable morning below that point.

On a host using the unified hierarchy, find the worker's cgroup from its process ID. Substitute a PID belonging to your own test worker.

```bash
cat /proc/1234/cgroup
```

If the entry reads `0::/lab/report` and the hierarchy is mounted at `/sys/fs/cgroup`, take these readings before and after one report.

```bash
cd /sys/fs/cgroup/lab/report || exit 1
cat memory.current memory.high memory.max
cat memory.events
```

The size values are bytes or the word `max` for an unlimited setting where applicable. If the files are missing, confirm the hierarchy and memory controller before trying to interpret the graph.

## Read the change in the counter

Suppose `high` goes from 18 to 143 while `oom_kill` stays at zero. That's 125 recorded high-boundary events. It doesn't tell you that 125 requests stalled or how long any one waited.

Repeat with half as many simultaneous reports and the same input. Compare elapsed time, queue length and the change in `high`. If the spikes vanish, try staggering reports before buying more RAM. If the queue still grows with a quiet memory counter, inspect CPU and disk waits. Check parent limits too. Several well-behaved workers can compete under one shared ceiling.

[Linux 5.0 memory controller documentation](https://raw.githubusercontent.com/torvalds/linux/v5.0/Documentation/admin-guide/cgroup-v2.rst)
