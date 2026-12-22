---
id: hur-2016-container-hosts
status: draft
archive_year: 2016
category: Containers
labels:
- Containers
- RancherOS
- Photon OS
description: Compare the two hosts by tracing a missing log message from an application to the collector. See why an empty Docker listing can mislead you.
---

# RancherOS or Photon OS? Ask who restarts the log service

The new containers are taking orders. The old ones have shut down. Your central log viewer still shows yesterday's orders and nothing from this morning.

Somebody runs `docker ps` on the host and points to the absence of a logging container. Should you start one?

On RancherOS you may be looking at an entirely different set of containers from the one running the system services. On Photon OS the component you're looking for might be a package installed on the host. Start another copy too quickly and tomorrow you may be explaining why every order appears twice.

## Two ways to look after a small host

RancherOS uses two Docker instances. System Docker looks after operating system services. One of the containers it starts runs the Docker instance used for normal application work. The project gives udev and rsyslog as examples of system services.

A Docker client talks to one daemon at a time. A listing from the application side describes what that daemon knows about. It's a little like checking the list of passengers in one railway coach to decide whether a person boarded the train.

VMware's Photon OS gives you a small Linux host with an RPM package database and the tdnf package manager. An administrator can maintain a host utility as a package and manage its process through the service manager. You can also choose to run a collector in a container. Record what you chose. The distribution name won't tell the next shift where you put it.

## Follow one order with no customer attached

Use a test deployment and an invented order number such as LAB-416. Arrange for the application to write it once through the same path as an ordinary order. Note the time and which replica handled it. In this example the application writes to standard output and the configured Docker logging driver supports local reads.

| Observation | Question it answers |
|---|---|
| The order appears in the test database | Did the application finish the transaction? |
| Its reference appears in the local application log | Did this replica emit the expected entry? |
| The receiver has a copy | Did the forwarding path deliver it? |
| A search finds it in the viewer | Did the viewer include that entry? |

Suppose the receiver has LAB-416 and the viewer doesn't. Check the selected time range, host label and index. Restarting the host logger at this point would disturb a path you've already seen working.

Now move the break one row earlier. The local record exists and the receiver has nothing. Find the forwarding process in the place your deployment defines. Does it still follow the old container's file after the replacement? Does the new replica carry the label the collector expects? If the driver sends directly to a remote service, the local step may be unavailable altogether.

## The rehearsal that would decide it for me

Give the maintenance notes to somebody who didn't build the host. Ask them to identify the collector, explain how it starts and find one test order after replacing the application container in a disposable guest.

A team comfortable managing system containers may find RancherOS straightforward. A team with a working RPM inventory and existing service checks may spend less time adapting Photon. I'd choose the setup where the next shift can find the missing order without restarting the one part of the shop that's still taking them.

[RancherOS 0.7 architecture](https://github.com/rancher/os/blob/v0.7.0/README.md) · [VMware Photon package management](https://vmware.github.io/photon/assets/files/html/1.0-2.0/tdnf.html) · [Docker logging drivers](https://docs.docker.com/engine/logging/configure/)
