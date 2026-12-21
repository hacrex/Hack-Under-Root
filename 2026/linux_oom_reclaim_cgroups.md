---
id: hur-2026-linux-oom-reclaim-cgroups
status: draft
category: Linux & OS
---

# What happens when Linux runs out of memory?

A process disappears even though the monitoring dashboard shows free memory. That is not necessarily a contradiction: a container can exhaust its own memory allowance while the host still has capacity.

## Memory pressure comes before the kill

Linux can reclaim clean file-backed pages and, where swap is configured, move eligible anonymous pages out of RAM. Reclaim costs time. An application may become slow well before an allocation fails. The MemAvailable field is generally more useful than MemFree for estimating memory available without swapping.

```bash
free -h
cat /proc/pressure/memory
vmstat 1
```

Pressure stall information reports time tasks spend stalled on memory pressure. Sustained stalls alongside swap activity or reclaim can explain latency without an OOM kill.

## Find the boundary that failed

On a cgroup v2 system, inspect the affected workload's cgroup rather than assuming the host is exhausted.

```bash
cat /sys/fs/cgroup/memory.current
cat /sys/fs/cgroup/memory.max
cat /sys/fs/cgroup/memory.events
journalctl -k | grep -iE 'oom|out of memory|killed process'
```

The root cgroup may not be the workload's cgroup; locate the correct path using the process's /proc/PID/cgroup entry. Counters such as oom and oom_kill help distinguish allocation pressure from actual kills. Kernel log access may require privileges.

A memory limit protects neighboring workloads but cannot make an application fit into that limit. Increasing it blindly can move the failure from a container to the entire node. Look for unbounded caches, growing queues, excessive concurrency and memory leaks before changing capacity.

Measure memory under representative load, including startup and peak concurrency. If a workload is killed only during a deployment, compare the overlapping old and new instances. The important question is not simply how much RAM exists, but which allocation boundary was reached and why.

References: [Linux cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html), [Pressure stall information](https://docs.kernel.org/accounting/psi.html).
