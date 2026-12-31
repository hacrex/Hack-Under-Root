---
id: hur-2025-ebpf-linux-observability-without-guesswork
status: draft
category: Linux & OS
archive_year: 2025
description: Use BCC runqlat to separate runnable time from time blocked on a dependency, then compare the result with an application trace.
labels:
- Linux
- eBPF
- Observability
---

# Is Linux making your service wait for a CPU? Read an eBPF run queue histogram

An export takes 480 milliseconds. The application accounts for 120 ms of database work and 60 ms of formatting. Assuming those spans don't overlap, there's a 300 ms gap. Was the worker waiting for a CPU?

A process that's ready to run can spend time in a scheduler queue before it gets a turn. A process asleep waiting for a database reply is in a different state. BCC's `runqlat` measures the first kind of wait. That distinction makes it a useful test of a very specific theory about those missing milliseconds.

## Start with a worker you can identify

Use a Linux lab host with the BCC tools installed, a compatible kernel and permission to collect scheduling telemetry. Check the installed tool's help. Some distributions package the command as `runqlat-bpfcc`. This example follows BCC 0.31 and uses a fictional host process ID.

```bash
ps -p 4321 -o pid,comm,nlwp
sudo runqlat -T -m -p 4321 10 3
```

Substitute the current host PID of your test worker. A PID seen inside a container can refer to a different process on the host. The flags request timestamps and millisecond buckets for one process, with three reports at ten-second intervals. Confirm the worker survives the capture. A restart gives it a new identity.

The tool tracks scheduler events and aggregates delays in kernel maps. A thread can be waking up or returning to the queue after being switched out while still runnable. Both can contribute observations.

## Read the right-hand end of the histogram

Imagine one report contains these counts, simplified for readability.

```text
wait in ms    events
0–1             940
2–3              47
4–7              10
8–15              2
16–31             1
```

One scheduling delay landed between 16 and 31 milliseconds. The bucket doesn't tell you the exact duration. It also doesn't tell you which HTTP request was running. A request can span many scheduling events, and several requests can share the same worker.

You can't assign the largest bucket to the slowest export or subtract it from a request percentile. Instead, compare windows of similar traffic. Line up the right-hand tail with the application trace and the start of any competing batch work.

## Move the competing job

On a disposable replica, repeat the export while moving a CPU-heavy job to a different time. Keep request volume and worker count steady. If both the long scheduling waits and export latency fall, investigate CPU placement and contention. If the histogram improves while the gap stays, instrument the wait for a database connection or the application queue next.

Use short collection windows and compare throughput with tracing off. Keep privileges limited to the approved diagnostic session. An empty report deserves a check of the PID, workload and probe attachment before anyone concludes that the scheduler was fast.

[BCC 0.31 runqlat source](https://github.com/iovisor/bcc/blob/v0.31.0/tools/runqlat.py) · [How eBPF works](https://ebpf.io/what-is-ebpf/) · [Linux BPF documentation](https://docs.kernel.org/bpf/)
