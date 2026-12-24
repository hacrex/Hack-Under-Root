---
id: hur-2024-container-cpu-period
status: draft
archive_year: 2024
category: Linux
labels:
- Linux
- Containers
- Performance
description: Read cgroup v2 CPU quota and throttling counters to explain why adding worker threads can make a small service slower.
---

# How a half-CPU container can use its whole allowance in 25 milliseconds

Two requests start together. Each has a worker ready and the host has idle cores. Both workers run briefly, pause and finish close to the next tenth of a second. The service looks like it's waiting on a timer.

Check the CPU budget shared by the workers. A container limited to half a CPU can briefly run on two cores and spend its allowance much earlier than the next refill.

## Read the budget in microseconds

From the application's actual cgroup v2 directory on a Linux 6.6 lab host, read these files. Confirm the directory first. The root of a host hierarchy can describe a very different group from the container.

```bash
cat cpu.max
cat cpu.stat
```

Take `50000 100000` as an example. The group can receive 50 milliseconds of CPU time during a 100 millisecond period. With no extra burst allowance and two continuously runnable workers each using a separate core, the group could consume roughly 50 milliseconds of CPU in 25 milliseconds of wall time.

That leaves about 75 milliseconds until the next period in this simplified example. Actual scheduling, time slices, parent limits and the instant the requests arrive will affect the pause.

## Look for a change during the slow interval

Compare `nr_periods`, `nr_throttled` and `throttled_usec` before and after a controlled burst. If 30 out of 100 periods report throttling, you know how often the budget constrained work. You still don't know that 30% of requests were delayed.

Repeat with one worker at the same arrival rate. A longer queue might offset a smoother execution time. Compare completed requests, queue delay and tail latency before changing concurrency.

If the throttling counters stay flat, inspect the parent cgroup and then the application's own waits. An idle host can coexist with a saturated database pool just as easily as a tight CPU quota.

[Linux 6.6 cgroup v2 CPU controller](https://raw.githubusercontent.com/torvalds/linux/v6.6/Documentation/admin-guide/cgroup-v2.rst) · [Kubernetes 1.30 resource limits](https://raw.githubusercontent.com/kubernetes/website/release-1.30/content/en/docs/concepts/configuration/manage-resources-containers.md)
