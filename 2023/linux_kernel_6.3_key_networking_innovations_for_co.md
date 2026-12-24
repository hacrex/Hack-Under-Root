---
id: hur-2023-linux-veth-accounting
status: draft
archive_year: 2023
category: Linux
labels:
- Linux
- Containers
- Networking
description: Trace a transfer across a virtual Ethernet pair and a host uplink to decide which Linux 6.3 counters belong on a bandwidth chart.
---

# Why summing container and host traffic can double your bandwidth graph

A container downloads a 100 MB file. The host chart rises by roughly 200 MB. Before opening a billing ticket, find out which interfaces the chart adds together.

A Linux virtual Ethernet pair works like two ends of a cable. A packet transmitted from one end appears on the receive side of its peer. On a bridged container host the same payload can contribute to counters on the physical interface, a bridge and the virtual pair.

## Draw the path of a single download

Assume an external server sends a file through the host's physical uplink to a container. On a quiet lab host with permission to inspect the relevant network namespaces, take counter readings on either side of one transfer.

```bash
ip -s link show dev eth0
ip -s link show type veth
```

Replace `eth0` with the actual uplink name. Repeat the first command inside the lab container using its interface name. Subtract each previous reading from the corresponding new reading.

Expect incoming bytes at the physical interface, outgoing bytes at the host end of the virtual pair and incoming bytes in the container. Summing receive bytes across host and container can count the same journey twice. Headers, acknowledgements, background traffic and offloading make an exact match unlikely.

## Move the source onto the same host

Repeat between two containers on the same local bridge with no external routing. The virtual counters should grow while the physical uplink stays close to its idle rate. If the uplink jumps too, check the destination address and the route the clients actually chose.

Use the external boundary for a host egress chart and the workload boundary for per-container consumption. Keep the cloud provider's billing data separate until you know which transfers it charges for. A counter that accurately describes workload activity can make a terrible estimate of the internet bill.

[Linux 6.3 interface statistics](https://raw.githubusercontent.com/torvalds/linux/v6.3/Documentation/networking/statistics.rst) · [Virtual Ethernet pairs](https://man7.org/linux/man-pages/man4/veth.4.html)
