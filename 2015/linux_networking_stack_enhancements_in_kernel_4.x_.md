---
id: hur-2015-tcp-progress
status: draft
archive_year: 2015
category: Linux
labels:
- Linux
- TCP
- Network diagnostics
description: Calculate TCP progress from two readings on one connection and explain why an acknowledged file can still be missing from the application.
---

# Linux 4.2 can count acknowledged bytes. Has the upload finished?

A customer sends a large order file. The network graph drops to zero and the browser is still waiting. The support desk asks whether it's safe to send the order again.

You want two answers. Did the other end of the connection acknowledge the bytes? Did the order system accept the order? The first tells you where to investigate. The second determines whether another click might place the same order twice.

## What's new in the socket information

Compare the TCP_INFO structure in the Linux 4.0 and 4.2 headers. The 4.2 version exposes counters including `tcpi_bytes_acked` and `tcpi_bytes_received`. An application can ask the kernel about its own connected socket with getsockopt. This lets the programmer follow one connection even when the machine is busy with other transfers.

Direction matters. On the sending side, the first counter helps you follow acknowledgement of outgoing data. The second describes data received in the other direction. Neither one is a progress meter for an individual order. A connection can carry more than one request.

For a program using these fields, check the length the running kernel actually returns before reading them. Compiling against newer headers tells the compiler where to find a field. It can't put that field into an older kernel's reply.

## Try two readings instead of one

Picture a test client using a single, already established connection for just one upload. The figures are illustrative. Take a baseline after setup and use the same socket throughout.

| Seconds | Acknowledged byte counter |
|---|---:|
| 0 | 12,000 |
| 4 | 4,206,304 |
| 8 | 4,206,304 |

Subtract the first reading from the second. The difference is 4,194,304 bytes, exactly four mebibytes. Over four seconds that's one mebibyte per second. The 12,000 bytes already counted belong outside the interval.

The flat section is more interesting. If the application supplied only four mebibytes in that interval, the sender may simply have run out of work. If it had plenty more ready, check how much it actually handed to the socket and whether the receiving side is keeping up. A flat graph alone can't distinguish an idle sender from a stalled transfer.

Start a fresh baseline if the client reconnects. Subtracting a reading from yesterday's socket from the first reading on a new one produces an impressive and entirely fictitious fall in traffic.

## The last machine to say yes

TCP can acknowledge data that the receiving program has yet to read. Put a front-end proxy in the path and the peer acknowledging your customer's data might be that proxy. The order database could be two machines further away.

Have the application attach a unique reference to the test order. Follow it through the front end and check for a committed order with that reference. Suppose the database contains it but the confirmation page timed out. Sending the same file again is exactly the wrong experiment.

For support, the useful improvement is a way to check that reference without submitting the order again. Keep the TCP counters for the engineer who needs to find where those eight seconds went.

[Linux 4.0 TCP header](https://github.com/torvalds/linux/blob/v4.0/include/uapi/linux/tcp.h) · [Linux 4.2 TCP counters](https://github.com/torvalds/linux/blob/v4.2/include/uapi/linux/tcp.h#L195) · [Kernel population of TCP_INFO](https://github.com/torvalds/linux/blob/v4.2/net/ipv4/tcp.c#L2708) · [TCP statistics in RFC 4898](https://www.rfc-editor.org/rfc/rfc4898)
