---
id: hur-2020-arc-outposts-factory
status: draft
archive_year: 2020
category: Hybrid cloud
labels:
- Hybrid cloud
- Azure Arc
- AWS Outposts
description: Follow one barcode scan from the factory floor to a database. Separate managing existing servers from moving compute closer to production.
---

# Azure Arc or AWS Outposts for a factory with a slow WAN?

A warehouse scanner pauses for nearly a second after each carton. The operations team wants a cloud dashboard for the servers. The packing team wants the pause gone. Put those requests on separate lines before you compare Azure Arc with AWS Outposts.

You can change who manages a server without moving it a single metre.

## Where does the scan wait?

Imagine a packing application making five sequential requests to a regional service. Each round trip takes 140 milliseconds before the service does any work. That adds up to 700 milliseconds of waiting. Putting the five lookups into one request could save roughly 560 milliseconds in network delay alone.

Check a trace from a real scan. Five requests that run concurrently won't add up the same way. If most of the pause happens inside one database query, a nearer web server may barely change the result.

## What would each purchase change?

Azure Arc-enabled servers let you bring existing physical or virtual machines into Azure management. If the warehouse already has suitable servers, you can apply management practices across sites while leaving the scanning application on local equipment. Enrolling a server doesn't move its remote database into the warehouse.

AWS Outposts brings supported AWS infrastructure to your premises. If your team wants to run an eligible workload locally using familiar AWS services, draw the diagram again with that workload on the rack. Where are the database, identity service and inventory reservation step? A local front end making five trips back to the Region can reproduce the original delay.

Include rack space, power, connectivity to the Region and capacity for a busy shift in the comparison. The equipment has to fit somewhere on site.

## Try one carton during a simulated outage

In a test environment, interrupt the application's route to its remote dependency. Can the operator see whether a scan was accepted locally, queued for synchronisation or rejected? Submit the same carton again and check the final stock count after recovery.

A local queue may be all you need for recording arrivals. Reserving the last item for two different customers requires a decision about who can promise stock while disconnected. Settle that rule before ordering hardware.

[Microsoft's Arc-enabled servers announcement](https://azure.microsoft.com/en-us/blog/bring-innovation-anywhere-with-azures-multicloud-multiedge-hybrid-capabilities/) · [AWS Outposts availability and prerequisites](https://aws.amazon.com/blogs/compute/running-aws-infrastructure-on-premises-with-aws-outposts/)
