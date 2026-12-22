---
id: hur-2020-balena-edge-buffer
status: draft
archive_year: 2020
category: Edge computing
labels:
- Edge computing
- balenaOS
- Storage
description: Size a persistent sensor queue for a disconnected shift, calculate how long it takes to drain and check which files survive a container replacement.
---

# How much local storage does a balenaOS gateway need overnight?

A gateway loses its Internet connection at midnight. By breakfast the link is back, but the dashboard is still missing two hours of measurements. Would a larger SD card have helped?

Only if the readings made it to a persistent location and the sender can eventually catch up.

## Start with one disconnected shift

Suppose 50 sensors each send one reading every ten seconds. That's five records per second. At 400 bytes per stored record, eight hours produces 144,000 records occupying 57,600,000 bytes, about 55 MiB.

Measure the space actually used by your queue on a test device. A database can add indexes and a journal. Storing every reading in a separate file may use a whole filesystem block for each one. At 4 KiB per file the same 144,000 records could consume roughly 563 MiB before directory overhead.

## Put the queue somewhere a release can find it

For a multicontainer application on balenaOS, declare a named volume and mount it at the directory the collector actually uses. Here's a shortened Compose example with an illustrative build directory.

```yaml
version: '2'
services:
  collector:
    build: ./collector
    volumes:
      - readings:/var/spool/readings
volumes:
  readings: {}
```

In a test deployment, disconnect the upstream receiver, write numbered samples and replace the collector container while retaining the named volume. Check the oldest record after the replacement. An empty queue could mean the application wrote to its default path elsewhere. Inspect its configured data directory before blaming the card.

## Budget for the morning too

If the receiver accepts 15 records per second while five new ones keep arriving, the backlog shrinks by ten per second. The eight-hour outage takes another four hours to clear. If the receiver can take only five per second, the queue never catches up.

Graph the age of the oldest unsent record beside free space. Decide in advance what to do near capacity. A weather station might keep hourly summaries. A system recording billable deliveries may have to pause and alert an operator. Both deserve a visible warning before the last free block disappears.

[balena multicontainer storage](https://docs.balena.io/learn/develop/multicontainer) · [Docker volume lifetimes](https://docs.docker.com/engine/storage/volumes/)
