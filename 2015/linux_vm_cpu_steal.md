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

## Give the host administrator something useful

Collect a few windows during a slow build and a few during a normal one. Keep the times, job durations and number of active build workers together. If the slow windows repeatedly coincide with rising steal, ask for the corresponding host scheduling figures.

A single busy virtual CPU can disappear into an average across eight. Inspect the individual cpu0, cpu1 and other lines if your job runs one thread at a time. And a zero on a platform that doesn't expose steal time settles very little. A stalled disk can keep the compiler waiting too.

[Linux 4.0 CPU accounting fields](https://github.com/torvalds/linux/blob/v4.0/Documentation/filesystems/proc.txt#L1269)
