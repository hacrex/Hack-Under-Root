---
id: hur-2015-linux-vm-cpu-steal
status: draft
archive_year: 2015
category: Cloud & DevSecOps
labels:
- Linux
- Virtualization
description: Read the steal counter in /proc/stat and use two samples to separate a current scheduling delay from an old spike.
---

# A slow Linux VM and a quiet CPU — where did the time go?

A build takes twice as long on the virtual machine this afternoon. The compiler hasn't changed. The CPU graph still has plenty of white space. Before you buy another virtual CPU, check the small column marked `st` in top.

On a guest that reports steal time, this is time the virtual CPU had to wait while the hypervisor scheduled other work. Your compiler can't spend those moments compiling. The time won't appear on its bill as user CPU either.

## Where a second of waiting can go

Consider a single build worker. For part of a second it's executing compiler instructions. Then it needs a header from disk. The worker sleeps while Linux waits for that read. Later it's ready to run again, but the hypervisor hasn't given its virtual CPU a turn on a physical processor.

Both pauses stretch the build. They suggest different investigations. For the first, ask what the storage was doing and whether a cold file cache forced additional reads. For the second, compare the guest's scheduling delay with the host's activity. Throwing more memory at the second pause because it helped with yesterday's cold cache can make for an expensive experiment.

A third possibility sits entirely inside the guest. If eight compiler processes compete for two available virtual CPUs, several can wait even when the hypervisor gives the machine every turn it asks for. Check the worker count before blaming the neighbours.

## A big counter can describe a quiet minute

Look at the first line of `/proc/stat`. The numbers accumulate over time, so the raw steal figure can look alarming on a machine that's been up for months. You need the difference over the interval that actually felt slow.

This Python 3 sample reads the aggregate line twice on Linux. It expects the eight CPU fields through steal.

```python
import time

def sample():
    with open('/proc/stat') as stats:
        fields = stats.readline().split()
    return [int(n) for n in fields[1:9]]

before = sample()
time.sleep(5)
after = sample()
change = [b - a for a, b in zip(before, after)]
total = sum(change)
if len(change) == 8 and min(change) >= 0 and total:
    print('Steal %.2f%%' % (100.0 * change[7] / total))
else:
    print('Check the counters and sample again')
```

Suppose the first eight counters advance by 2,000 ticks altogether and steal accounts for 160. That's 8% across the guest over this interval. The example leaves out the later guest accounting fields to avoid counting time twice.

### Read the subtraction once by hand

Here's a reduced, fictional pair of readings to go with that 8% figure. The middle row combines all the other CPU categories just to keep the arithmetic visible.

| Counter | First sample | Second sample | Increase |
|---|---|---|---|
| Steal | 90,000 | 90,160 | 160 |
| Other seven categories | 910,000 | 911,840 | 1,840 |
| Total | 1,000,000 | 1,002,000 | 2,000 |

Dividing 90,160 by 1,002,000 would answer a question about the guest's accumulated history. Dividing 160 by 2,000 describes the window you just watched. Neither calculation means that a build taking 100 seconds would finish in exactly 92 seconds on a different host. Some of the delay may occur on a CPU the build wasn't using.

The code declines to calculate a percentage if a counter goes backwards. Save the raw lines and take a fresh pair rather than turning the drop into negative waiting time.

## Give the host administrator something useful

Collect a few windows during a slow build and a few during a normal one. Keep the times, job durations and number of active build workers together. If the slow windows repeatedly coincide with rising steal, ask for the corresponding host scheduling figures.

A single busy virtual CPU can disappear into an average across eight. Inspect the individual cpu0, cpu1 and other lines if your job runs one thread at a time. And a zero on a platform that doesn't expose steal time settles very little. A stalled disk can keep the compiler waiting too.

[Linux 4.0 CPU accounting fields](https://github.com/torvalds/linux/blob/v4.0/Documentation/filesystems/proc.txt#L1269)
