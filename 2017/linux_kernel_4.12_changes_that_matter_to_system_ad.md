---
id: hur-2017-bfq-desktop
status: draft
archive_year: 2017
category: Linux 4.12
labels:
- Linux 4.12
- Storage
- Performance
description: Compare backup throughput with the time a user spends waiting for a file. Read the active Linux I/O scheduler and design a fair BFQ rehearsal.
---

# Linux 4.12 and BFQ — would you trade a minute of backup time for a responsive desktop?

Every afternoon at four the backup starts. The clerk clicks an invoice and waits. At half past four the backup report arrives with a perfectly respectable transfer rate.

The two people reading the report want different things. The administrator wants the copy finished before the office closes. The clerk wants the next page on the screen before the customer asks again.

Linux 4.12 includes Budget Fair Queueing, or BFQ. It's worth a look on a shared desktop precisely because the biggest number in the backup report can go down while the machine becomes nicer to use.

## A long queue and one small read

Imagine a hard disk working through a stream of large sequential requests. A small read arrives for an invoice stored elsewhere. Finishing a long stretch of nearby work can help the disk move a lot of data. It can also keep the clerk waiting for a very small amount of it.

BFQ allocates service in budgets and can give extra attention to interactive work. The kernel documentation describes a deliberate preference for low latency in its default configuration. On a rotating disk, switching between distant pieces of work can cost time moving the head. There's a real trade to measure here.

## Check the device before testing it

On a Linux test machine, identify the block device holding the files. Use your actual whole-device name in place of sda on the second line.

```bash
lsblk -o NAME,TYPE,MOUNTPOINT
cat /sys/block/sda/queue/scheduler
```

The active scheduler appears in square brackets. If you see bfq without brackets, it's available there but another scheduler is selected. If it's absent, check the distribution's kernel configuration and whether the device uses the appropriate block queue. The upstream 4.12 option is for the multiqueue block layer.

A laptop with the backup on one disk and the invoices on another is already a different experiment. Trace any logical volumes back to the device where the requests actually meet.

## Keep both stopwatches

Here are invented results for two runs of the same backup on a spare workstation. The clerk opens the same five test documents at agreed points in each run.

| Run | Backup duration | Five opening times in seconds |
|---|---:|---|
| A | 20 minutes | 1, 1, 2, 7, 9 |
| B | 21 minutes | 1, 1, 2, 2, 3 |

The median opening time is two seconds in both runs. You could publish that number and miss nearly everything the clerk cares about. The five waits add up to 20 seconds in A and nine in B. The longest individual wait falls from nine seconds to three.

I'd ask for repeated runs before blaming or crediting a scheduler. Reverse the order, keep the workload comparable and account for files already in memory. A second attempt served from cache can flatter whichever configuration happens to go last.

If the backup must finish in twenty minutes, run B misses its deadline. If you have half an hour and customers are queuing at the desk, B deserves another trial. For a machine that's idle all night, moving the backup may solve the whole problem without touching a kernel setting.

[BFQ in the Linux 4.12 tree](https://github.com/torvalds/linux/blob/v4.12/Documentation/block/bfq-iosched.txt) · [Build options](https://github.com/torvalds/linux/blob/v4.12/block/Kconfig.iosched) · [Linux 4.12 release notes](https://kernelnewbies.org/Linux_4.12)
