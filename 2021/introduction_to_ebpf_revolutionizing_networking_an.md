---
id: hur-2021-ebpf-runqlat
status: draft
archive_year: 2021
category: Linux
labels:
- Linux
- eBPF
- Performance
- BCC
description: Read a runqlat histogram from BCC. Separate scheduler delay from time asleep on a socket and avoid turning scheduler events into request counts.
---

# Your Linux worker is ready. How long does it wait for a CPU?

A web worker spends 80 milliseconds between receiving two chunks of a response. For most of that interval it uses no CPU. Was it waiting for the network, or was it ready to work while something else occupied the processor?

The scheduler can tell you about the second wait. BCC's `runqlat` uses eBPF to collect that evidence without printing a line for every context switch.

## Start the stopwatch at the right moment

Imagine the worker goes to sleep at millisecond zero. Data arrives and the kernel makes the worker runnable at 72 milliseconds. The scheduler gives it a CPU at 80 milliseconds. The run queue delay is eight milliseconds. The first 72 belong to a different investigation.

A task can also lose its turn while it still has work to do. The tool accounts for the wait until it runs again. It keeps timestamps and histogram counts in kernel maps so the user-space tool can read a summary.

## Take a short sample

On an authorised Linux test host with BCC installed, a compatible kernel and permission to trace the scheduler, find your worker's process ID. This example assumes the BCC tool is on the path as `runqlat` and the test PID is 4321.

```bash
sudo runqlat -m -p 4321 10 3
```

The options request millisecond buckets for the selected process, printed every ten seconds for three intervals. Some distributions install the tool as `runqlat-bpfcc`. Check the installed help first. If attaching fails, verify the BCC and kernel combination before treating an empty display as a measurement.

Suppose one interval contains 980 waits under two milliseconds, 16 between two and seven, and four in the 8–15 millisecond bucket. Four of a thousand observations reached that last range. Calling that 0.4 percent of web requests would be a mistake. One request can wake the worker several times.

## Repeat while the slow request is happening

Compare a quiet interval with a busy one. Keep the same workload and move a competing batch job to another time. If the long waits and response delays shrink together, check CPU placement and competing work. If the queue stays short during slow responses, line up the application trace with network and storage timings.

On a busy machine the tracing itself has a cost. Compare a run with the tool off before trusting a small difference.

[BCC runqlat manual](https://raw.githubusercontent.com/iovisor/bcc/v0.19.0/man/man8/runqlat.8) · [How the histogram is collected](https://raw.githubusercontent.com/iovisor/bcc/v0.19.0/tools/runqlat.py)
