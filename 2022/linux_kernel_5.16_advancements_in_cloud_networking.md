---
id: hur-2022-linux-port-budget
status: draft
archive_year: 2022
category: Linux
labels:
- Linux
- Networking
- Virtual Machines
description: Calculate a Linux 5.16 guest's automatic source port budget and separate local limits from a shared NAT bottleneck.
---

# How many outbound connections can one Linux VM make to the same service?

A job opens one short TCP connection per invoice. At the end of the month a few workers start reporting `Cannot assign requested address`. CPU sits at 20%. Adding another worker on the same VM could make the queue longer.

Start with one destination IP, one destination port and one local address. Each simultaneous TCP connection needs a distinct combination of those endpoints. When the first three values stay fixed, the guest has to find a different source port.

## Count what the guest can allocate

Read these values in the network namespace running the worker. The example uses the Linux 5.16 networking settings.

```bash
cat /proc/sys/net/ipv4/ip_local_port_range
cat /proc/sys/net/ipv4/ip_local_reserved_ports
ss -s
```

Suppose the first line reads `32768 60999`. Both endpoints count, so the range contains 28,232 ports. If `40000-40999` is reserved for local services, automatic allocation skips 1,000 of those. A second reservation at `8080` costs nothing inside this range.

The remaining 27,232 is a starting budget. Existing binds and connections in teardown can reduce what's available. A machine-wide count of sockets in TIME_WAIT includes unrelated destinations. Narrow a socket listing to the invoice service and compare it with the worker's actual error times.

## Why a second VM sometimes changes nothing

Two guests can have plenty of free local ports and still share a congested outbound translation gateway. Inspect its allocation failures separately. A timeout at that boundary and an immediate local address error call for different investigations. Also confirm the source address still exists after a VM network change.

Try connection pooling on a small worker group. Measure new connections per second alongside completed invoices and tail latency. If handshakes fall but latency climbs, check how long requests wait for a free pooled connection. A pool of two can turn a port problem into a queue problem.

[Linux 5.16 IP settings](https://raw.githubusercontent.com/torvalds/linux/v5.16/Documentation/networking/ip-sysctl.rst)
