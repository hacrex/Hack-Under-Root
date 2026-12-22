---
id: hur-2015-calico-route
status: draft
archive_year: 2015
category: Networking
labels:
- Networking
- Project Calico
- Docker
description: Follow a reply through two Linux hosts and see how a stale route can break an application even when the new container is running.
---

# Project Calico and the container that moved to another host

A container starts on a different machine. The application inside it answers a local request. The web server on the next rack still times out.

Where would you look first? If the application kept its address, find out where the web server's host thinks that address lives. You may be sending orders to a perfectly healthy machine that no longer has anybody there to take them.

## A small network you can draw on paper

Project Calico treats the Linux host as a router for the workloads attached to it. The hosts can exchange reachability information using BGP, the Border Gateway Protocol. You may have met BGP in a discussion about Internet providers. Here the question can be as small as which host knows how to deliver traffic to one container.

Imagine three servers on the same physical network. These addresses are for the example, and the table deliberately leaves out other routes.

| Host | Host address | Workload at 09:00 |
|---|---|---|
| A | 192.0.2.11 | Web, 10.8.0.7 |
| B | 192.0.2.12 | Orders, 10.8.0.9 |
| C | 192.0.2.13 | Spare |

A packet from Web for 10.8.0.9 reaches the routing decision on A. In this simple design, A's route for that individual address points to B. B has the local route that delivers it to Orders. For the response B needs a route back towards 10.8.0.7 on A.

BGP helps distribute the information used to make these decisions. The application data takes the ordinary forwarding path. Your order doesn't pass through a BGP conversation.

## Now move one line of the table

At 09:10 the original Orders container is retired and a replacement on C receives the same workload address. Assume the old one is stopped before the address is reused. B's old advertisement needs to go away and reachability through C needs to become known.

Suppose the operator's route snapshot from A still shows 10.8.0.9 through 192.0.2.12. That explains how a perfectly good local test on C can coexist with a failed remote request. Check when the snapshot was taken and compare the route B withdrew with the one C announced. A picture from 09:09 is correct and useless.

If A now points to C, check C's return route. A missing reply can look exactly like a missing request from the browser's end. A valid path in both directions still leaves another question. Does the intended network policy permit this particular application conversation?

## What if the address changed too?

Give the replacement 10.8.0.19 instead. Every route may now be correct while the web process still has 10.8.0.9 in its configuration. Check the address the application actually selected before you spend an afternoon studying routing updates.

For a move between hosts, keep the old and new workload addresses, the two host addresses and the time of the change together. That short maintenance note can explain more than a screenful of container names.

[Calico's Docker design](https://www.tigera.io/blog/calico-and-docker-containers/) · [Docker 1.7 integration](https://www.tigera.io/blog/calico-docker-1-7-libnetwork/) · [BGP route advertisements and withdrawals](https://www.rfc-editor.org/rfc/rfc4271)
