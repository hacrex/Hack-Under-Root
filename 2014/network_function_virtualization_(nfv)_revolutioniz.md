---
id: hur-2014-nfv-shared-host
status: draft
archive_year: 2014
category: Networking
labels:
- Networking
- NFV
- Virtualization
description: Trace two branch gateways through their hosts and switches. Work out which failures the second virtual machine actually covers.
---

# Two virtual network appliances can still have one point of failure

The branch office has two gateways. Both answer their health checks. Then somebody takes a single server down for a memory upgrade and the entire branch disappears.

If both gateways lived on that server, the maintenance window has just revealed more about the design than a month's worth of green lights.

Network Functions Virtualisation, or NFV, lets an operator run functions such as routing or traffic filtering in software on general-purpose infrastructure. It's attractive when opening a branch means waiting weeks for a particular appliance. You can prepare another software instance fairly quickly. The difficult part is deciding where it can run without sharing the very fault it was meant to survive.

## Follow a packet out of the office

Picture a branch with two virtual gateways, A and B. A handles the traffic. B waits to take over. Both run on host 1. Each has its own virtual network interface and its own operating system.

A packet leaving a desk reaches the access switch, travels over a cable to host 1 and passes through the host's virtual switch to gateway A. After the gateway processes it, the packet still needs a route out towards the provider.

Draw B's path in a second colour. If the only difference is the last few centimetres of your drawing inside host 1, you've bought useful protection against a guest failure and very little protection against host maintenance.

The ETSI framework separates the software function from the computing, storage and networking resources beneath it. That distinction gives you a practical way to review the drawing. Cover up the gateway names and look for the resources both colours still cross.

## Move the spare and count again

Try three placements on paper. Assume the spare is configured correctly and can take over when the active gateway disappears.

| Layout | If host 1 stops | If switch 1 stops |
|---|---|---|
| Both guests on host 1 | Both lost | Both lost |
| One guest per host, both on switch 1 | B can run | Both lose their path |
| Separate hosts and separate working switch paths | B can run | B has another path |

The last row still says nothing about power or the line to the provider. Two switches on one power strip make for a very short second drawing. If the branch has a single external circuit, put that fact on the drawing as well. You can then decide whether a second circuit is worth paying for.

## A spare needs enough room to work

Suppose each of two hosts handles 55,000 packets per second in normal service. In a lab with the same packet sizes and filtering rules, one host starts dropping traffic above 90,000 packets per second. Those are example numbers, not a benchmark for a particular product.

After losing one host, the survivor would need to handle 110,000 packets per second if all traffic moves across. The standby could come up exactly on schedule and the branch would still have a miserable afternoon. Rehearse with both the normal traffic mix and the busiest hour you intend to cover.

## Test a conversation that began before the failure

In an isolated lab, keep a long file transfer going while you take one test gateway out of service. Start a second transfer after the change. The new one can succeed while the first stalls if the spare has no record of the original connection.

Write down whether existing sessions survived, how long new connections took to succeed and what happened under load. Those are three different promises. For a branch that spends its day uploading large drawings, the first may matter considerably more than the time it takes to start a guest.

[ETSI NFV architectural framework, October 2013](https://www.etsi.org/deliver/etsi_gs/nfv/001_099/002/01.01.01_60/gs_nfv002v010101p.pdf)
