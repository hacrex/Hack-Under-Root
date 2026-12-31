---
id: hur-2025-linux-cgroups-v2-resource-management
status: draft
category: Linux & OS
archive_year: 2025
labels:
- Linux
- cgroup v2
- systemd
description: Compare memory.high events, current usage and pressure while a systemd service slows down without an OOM kill.
---

# Why a Linux service slows down before it hits MemoryMax

A thumbnail worker normally takes 200 milliseconds per picture. During a large upload it needs two seconds. Its memory chart peaks at 780 MiB, comfortably below a 1 GiB limit. The kernel hasn't killed anything.

Check whether the service has a second, lower boundary. With cgroup v2, crossing `memory.high` can send allocating tasks into reclaim. Time spent finding reusable pages is time those workers can't spend resizing pictures.

## Find the group the service actually runs in

On a systemd host using the unified hierarchy, substitute your service name. Check that the reported path belongs to the running unit before reading it.

```bash
systemctl show thumbs.service -p ControlGroup -p MemoryHigh -p MemoryMax
```

Suppose the group is `/system.slice/thumbs.service`. These counters describe that group and, where applicable, its descendants.

```bash
cd /sys/fs/cgroup/system.slice/thumbs.service || exit 1
cat memory.current memory.high memory.max
cat memory.events
cat memory.pressure
```

Read the files before and during a repeatable upload. The memory values are in bytes unless a limit reads `max`. The event counts accumulate, so keep both readings.

## A limit can work exactly as configured and still hurt

Imagine `MemoryHigh` is 700 MiB. During the upload the high counter rises from 18 to 246, while `oom_kill` stays at zero. That's 228 additional high events. It doesn't mean 228 requests were slow. Check the growth in the pressure totals and the request timings over the same interval.

If pressure and latency rise together, reduce simultaneous image decodes in a lab run. Keep the images and arrival rate constant. Compare end-to-end completion time, including time waiting for a worker. Trading a reclaim delay for a longer queue may leave customers waiting just as long.

If the counter barely moves, inspect the parent slice and storage waits. Several individually modest services can share a constrained parent. Check available host capacity before raising a boundary that protects the rest of the machine.

[Linux cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html) · [systemd resource controls](https://www.freedesktop.org/software/systemd/man/latest/systemd.resource-control.html)
