---
id: hur-2020-linux-58-rss
status: draft
archive_year: 2020
category: Linux
labels:
- Linux
- Networking
- Receive side scaling
description: Trace a single TCP flow to a receive queue. Compare per-CPU interrupt counts with application throughput before increasing the queue count.
---

# Linux 5.8 network tuning when one CPU is busy and seven are idle

A file server has eight CPUs. The monitoring graph sits near 13 percent utilisation while a single transfer struggles to go any faster. One fully occupied CPU out of eight works out to 12.5 percent. That average is worth unpacking.

Open the per-CPU view first. Then look at how the network card hands work to those CPUs.

## Why the same queue keeps winning

Receive side scaling, or RSS, lets a network card distribute arriving packets across several receive queues. A common arrangement hashes addresses and ports and uses the result to choose an entry in a table of queue numbers.

Packets belonging to one TCP connection generally carry the same inputs to that calculation. Keeping them together helps preserve ordering. Adding queues gives other connections more possible destinations while the original connection may continue to land on one queue.

On a Linux 5.8 lab host with a driver that supports these queries, replace `eth0` with the receiving interface.

```bash
ethtool -l eth0
ethtool -x eth0
cat /proc/interrupts
```

The first query shows channel limits and current settings. The second asks for the receive distribution table. A virtual adapter may expose neither. In that case check the guest driver and virtual hardware configuration before assuming that the host has only one queue.

## Compare the same transfer two ways

Take interrupt readings before and after a sustained test. Suppose the counter for one receive vector rises by 18,000 on CPU 2 while the others barely change. That's a clue about where interrupts arrived. Interrupt coalescing can group several packets into one notification, so those 18,000 interrupts aren't a packet count.

Repeat with several independent connections between the same lab machines. Keep the total data volume fixed. If more queues become active and aggregate throughput climbs, distribution probably matters. If the same application thread stays pinned at full utilisation, profile its work too.

For a backup job that always uses one connection, a faster eight-stream demonstration may be irrelevant. Measure the time to complete the backup before changing interrupt placement across the entire host.

[Linux 5.8 networking scaling guide](https://raw.githubusercontent.com/torvalds/linux/v5.8/Documentation/networking/scaling.rst)
