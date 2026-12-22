---
id: hur-2019-xdp-packet-counts
status: draft
archive_year: 2019
category: Linux
labels:
- Linux
- XDP
- Networking
description: Read the Linux 5.2 XDP example on paper. Trace a packet through a per-CPU counter and learn why a high count can coexist with zero useful deliveries.
---

# What a Linux 5.2 XDP packet counter leaves out

A network benchmark claims ten million packets per second. Before comparing it with your web server, find the line of code that decides what happens to each packet after it's counted.

The Linux 5.2 source tree has a wonderfully blunt example. Open `samples/bpf/xdp1_kern.c` as text. Leave it there. This sample discards traffic and could cut off a machine if attached to its active interface.

## Read the last line first

The example returns a variable called `rc`. Follow it back up the function. Its value starts at `XDP_DROP` and stays there. The counter and the decision to deliver a packet are independent pieces of work.

For an ordinary IPv4 packet with complete headers, the example extracts the protocol number and uses it as a key into an array. TCP lands in slot 6. The program increments the matching counter and returns its decision. A TCP packet can therefore add one to the chart without ever reaching a listening socket.

The array is per CPU. Imagine that over a one-second interval one CPU's TCP count rises by 60,000 and another's by 40,000, with no other active CPUs. Summing the changes gives 100,000 counted packets. Reading just the busiest CPU would miss two fifths of the work. Neither figure measures completed HTTP requests.

## Even the denominator needs a name

The sample checks that it has enough bytes before reading a header. A short Ethernet frame can return before the array update. Some other inputs reach slot zero. Adding every slot tells you how often this program reached its counters. It may still differ from a device's receive count.

When comparing cloud machines, ask for packet sizes, number of queues, CPU allocation and the action each test takes. Counting and discarding a small frame, passing it to the network stack and completing a response place very different demands on the host.

For a web service, pair the interface rate with successful responses and their latency over the same interval. A result that looks spectacular in the first column can have a perfectly round zero in the second.

[Linux 5.2 XDP example source](https://raw.githubusercontent.com/torvalds/linux/v5.2/samples/bpf/xdp1_kern.c)
