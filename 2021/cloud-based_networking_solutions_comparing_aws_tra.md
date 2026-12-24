---
id: hur-2021-hub-return-routes
status: draft
archive_year: 2021
category: Cloud networking
labels:
- Cloud networking
- AWS Transit Gateway
- Azure Virtual WAN
- Routing
description: Trace a request and reply between two spokes. See how route association and propagation decide which networks can reach a shared service.
---

# AWS Transit Gateway and Azure Virtual WAN through one failed connection

A development machine can reach the shared package server. A second machine in production times out. Both networks have a route to the server through the same hub.

Start on the server side. Which table will the hub consult when the reply arrives?

## Sketch three networks, then turn the page around

Imagine development uses `10.10.0.0/16`, production uses `10.20.0.0/16` and shared services uses `10.30.0.0/16`. The package server is `10.30.1.8`. These are example networks for either cloud, each using a single regional hub.

You want both application networks to reach the server and neither to get a direct route to the other. Two terms carry most of the design.

**Association** selects the table consulted for traffic arriving at the hub from a connection. **Propagation** puts a connection's routes into selected tables. A route can be present in a table that your packet never uses.

## On AWS, follow the attachment

With Transit Gateway, associate the two application VPC attachments with an application table. Propagate the shared VPC route into that table. Associate the shared attachment with a second table and propagate both application prefixes into it.

Now omit the production prefix from the second table. A request from `10.20.1.4` can still follow the shared route to the server. The response enters the hub from the shared attachment. Its table knows development but has no matching production route. Assuming no fallback, the reply stops there.

Check the VPC subnet route tables on both ends too. The shared subnet needs to send application traffic to the transit gateway before the hub gets a vote.

## On Azure, look at the effective routes

With an Azure Virtual WAN Standard hub, draw the same two tables for the virtual network connections. Associate each connection with the table it needs on ingress. Choose the tables that should learn its prefix through propagation. Inspect the effective routes for the shared connection and the server's network interface. A route visible in the hub can still lose to a more specific route on the way out.

For either design, test the actual package request from both clients. Then check that a broader default route hasn't reopened a path between the application networks. Keep access restrictions on the service as well. A route to a subnet says nothing about which machine should be allowed to fetch a package.

[AWS Transit Gateway route table examples](https://aws.amazon.com/blogs/architecture/field-notes-working-with-route-tables-in-aws-transit-gateway/) · [Azure Virtual WAN hub routing](https://learn.microsoft.com/en-us/azure/virtual-wan/about-virtual-hub-routing)
