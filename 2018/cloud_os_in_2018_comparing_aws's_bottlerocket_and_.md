---
id: hur-2018-container-host-replacement
status: draft
archive_year: 2018
category: Cloud
labels:
- Cloud
- Amazon ECS
- Google Cloud
- Containers
description: Follow a log collector through a host replacement on ECS and Google Compute Engine. Find out which settings and unread records survive.
---

# Choosing between an ECS-optimized AMI and Container-Optimized OS for a log collector

Your containers are back in service. The graph of incoming requests looks normal. Where did the last seven minutes of application logs go?

Try replacing one disposable worker before you choose how to install a log collector. That's a much better test of a container host than watching it start Docker.

## Start with the collector you already have

Say your collector arrives as an RPM. Its installer adds a service, puts configuration under `/etc` and saves a cursor on the local disk. That cursor is a bookmark. After a restart, it tells the collector which part of a file it has already sent.

An Amazon ECS-optimized Amazon Linux image comes with Docker and the ECS agent. For a team already packaging software for Amazon Linux, building and testing a derived image with the collector is a reasonable first experiment. Record the base image and collector versions. Each base image update now means rebuilding and testing your derivative.

Google's Container-Optimized OS has a read-only root filesystem. A package installer that expects to write under `/usr` runs into that design immediately. If your vendor supplies a container, test it with just the log directory exposed for reading and a separate place for its cursor. Check the permissions with the actual service account. A running collector can spend all day reading an empty directory.

## Put a number on a missing tail

In a private test, have one worker emit numbered lines 1 through 100. Suppose the receiver acknowledges 93 before you replace the worker. The replacement reports healthy. Look up the original run identifier at the receiver.

If 94 through 100 lived only on the discarded disk, a perfect copy of the collector configuration cannot recover them. If you kept the file but lost the cursor, you may receive the first 93 twice. Count distinct line numbers as well as total deliveries.

Repeat with a planned drain. Stop accepting new work, wait for the final line to arrive, then retire the worker. If that fixes the gap, add the drain to maintenance. For records you must retain through a sudden failure, design a durable handoff earlier in the application. Either host can disappear before its collector finishes.

[Amazon ECS release history](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/document_history.html) · [Google's Container-Optimized OS design](https://cloud.google.com/blog/products/gcp/container-optimized-os-from-google-is-generally-available)
