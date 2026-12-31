---
id: hur-2026-linux-oom-reclaim-cgroups
status: draft
category: Linux & OS
archive_year: 2026
labels:
- Linux
- Memory
- cgroup v2
description: Investigate an OOM kill with local and parent counters, kernel messages and a timeline that accounts for memory released by the victim.
---

# Linux killed a worker while the host had free RAM. Which limit mattered?

The graph shows 6 GiB available. A worker disappears. The supervisor starts a replacement, and the next sample looks healthier still.

That second sample may show the memory the first worker just released. There's also a smaller boundary worth checking. A process can exhaust the memory allowed to its cgroup while the rest of the host has plenty to spare.

## Locate the workload before reading counters

On a Linux host using cgroup v2, identify the surviving worker or its service manager. Replace the example PID. Read these from the host's view of the hierarchy.

```bash
cat /proc/4321/cgroup
cat /proc/pressure/memory
journalctl -k --since "30 minutes ago" | grep -iE 'oom|out of memory|killed process'
```

Use the reported path below `/sys/fs/cgroup`. In that directory inspect `memory.current`, `memory.max`, `memory.events` and `memory.events.local`. Look at the parent too. Hierarchical events can include descendants, while the local file narrows attribution. A replacement container may already have a new directory with fresh counters.

## Reconstruct the minute the chart missed

Suppose a worker group has a 2 GiB limit. Two image decoders each allocate about 900 MiB, and the service already uses 400 MiB. Together they need roughly 2,200 MiB. A post-restart reading of 400 MiB doesn't describe that peak.

Linux can reclaim clean file-backed pages and may use swap when configured and permitted. Pressure and high-limit events can climb as tasks wait for reclaim. An increase in `oom_kill` indicates a killed process belonging to the group. Correlate the victim and cause with the kernel record. A historical counter alone can't date the incident.

On a lab replica, replay the same files with one decoder and then two. Record peak usage, queue delay and completed work. If concurrency explains the failure, compare a bounded queue with a larger memory budget. Check neighbouring workloads before borrowing the spare RAM the dashboard appeared to promise.

[Linux memory controller](https://docs.kernel.org/admin-guide/cgroup-v2.html) · [Pressure stall information](https://docs.kernel.org/accounting/psi.html)
