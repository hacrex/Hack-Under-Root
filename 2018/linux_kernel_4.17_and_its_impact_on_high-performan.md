---
id: hur-2018-linux-interface-rates
status: draft
archive_year: 2018
category: Linux
labels:
- Linux
- Networking
- Performance
description: Convert Linux interface counters to megabits per second, then explain why a fast network graph can coexist with a slow file transfer.
---

# Did Linux 4.17 speed up your network? Read the right byte counter

A file copy reports 85 MB/s while the network graph hovers near 800 Mb/s. Is the new kernel wasting 15 percent of your link?

First put both readings in the same units. Then ask a less obvious question. Was the file copy the only thing using that interface?

## Take two readings on the receiving host

On a Linux 4.17 test machine, identify the interface carrying the copy. Replace `eth0` below with its name. Start a long transfer between your own test machines and sample the middle of the run.

```bash
iface=eth0
stats=/sys/class/net/$iface/statistics
for sample in 1 2
do
  date +%s
  cat "$stats/rx_bytes" "$stats/rx_dropped"
  if [ "$sample" = 1 ]; then sleep 10; fi
done
```

Each group gives a timestamp, bytes received and packets dropped at this reporting point. These are cumulative counters. Subtract the first reading from the second. If the interface was recreated or the later number is smaller, discard the interval.

Suppose the byte count goes from 3,100,000,000 to 4,100,000,000 in ten seconds. That's 100,000,000 bytes per second. Multiply by eight and divide by a million to get 800 Mb/s. A file program counting decimal megabytes at 85 MB/s accounts for 680 Mb/s. A program counting MiB instead would account for about 713 Mb/s.

## Find the other traffic before blaming TCP

Imagine a second job receiving 14 MB/s of backups on the same interface. Together the two applications now report 99 MB/s. A small difference is plausible because the interface and the programs count different parts of a transfer. Repeat with the backup scheduled outside the test.

If the gap stays large, compare a memory-to-memory transfer with a file copy and inspect receiver disk activity. A change in the file result alone points you toward storage. An increase in dropped packets deserves a separate look at the receive path. A flat drop counter here cannot clear every switch along the route.

For a kernel comparison, boot both versions on the same hardware. Keep the peer, file, route and background jobs fixed. Record several intervals so one conveniently quiet ten seconds doesn't win the argument.

[Linux 4.17 interface counter definitions](https://raw.githubusercontent.com/torvalds/linux/v4.17/Documentation/ABI/testing/sysfs-class-net-statistics)
