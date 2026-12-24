---
id: hur-2023-linux-pressure-stalls
status: draft
archive_year: 2023
category: Linux
labels:
- Linux
- Performance
- Observability
description: Interpret pressure stall information on Linux 6.3 and use cumulative stall time to investigate short bursts of slow requests.
---

# The Linux server has free CPU. Why does every request pause together?

Every minute the checkout page pauses for a second. Average CPU use looks comfortable. A minute-long average can easily hide a short interval when every worker waits for storage.

On a Linux 6.3 system with pressure stall information enabled, read `/proc/pressure/io` during a slow period. The figures describe time tasks lose waiting for a resource. That gives you a different question to ask from “How busy is the disk?”

## Read the two clocks

```bash
cat /proc/pressure/io
sleep 10
cat /proc/pressure/io
```

In the `some` row at least one task is stalled on I/O. In `full` all non-idle tasks in the measured group are stalled on it together. Full time is included in some time. Adding the rows would count part of the pause twice.

The averages smooth pressure over different time scales. For a short experiment compare the cumulative `total` values, measured in microseconds. Suppose `some` increases by 2,000,000 and `full` by 600,000 over exactly ten seconds. That's 20% of the interval with at least one stalled task and 6% with all active work stalled. Use the actual elapsed interval for precise measurements.

## Why the host can look fine

One unrelated CPU worker can keep making progress while every checkout worker waits. System-wide full pressure can therefore stay low. On cgroup v2 with pressure accounting available, read `io.pressure` in the service's own cgroup and compare the same interval.

Line those readings up with request times and the start of scheduled writes. Move one batch job in a controlled test. If the pressure peak moves with it but the checkout pause stays put, investigate another shared dependency such as a connection pool.

Pressure tells you when progress stopped. Finding the operation responsible still takes application timings and a change you can repeat.

[Linux 6.3 pressure stall information](https://raw.githubusercontent.com/torvalds/linux/v6.3/Documentation/accounting/psi.rst)
