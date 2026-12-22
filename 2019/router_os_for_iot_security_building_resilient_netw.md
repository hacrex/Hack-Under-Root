---
id: hur-2019-routeros-iot-lease
status: draft
archive_year: 2019
category: RouterOS
labels:
- RouterOS
- DHCP
- IoT
description: Follow an address through a DHCP lease change. Check why an IP-based device label can follow the wrong equipment and how to retire it safely.
---

# Your printer has yesterday's sensor address. What did RouterOS remember?

The monitoring page says the storeroom sensor is online. Someone has already removed its batteries. Walk over to the new label printer and you may find the missing explanation.

An address tells your monitor where it received an answer. A DHCP server can give that address to a different client once the old lease is available again.

## Rebuild the handover

Suppose the sensor last reported a temperature at 09:00 from `192.168.40.27`. Its lease expires at noon. A printer joins at 12:20 and receives the same address. At 12:21 a reachability check turns green. The last temperature on the screen is still 24 degrees.

Open the DHCP lease list on your RouterOS gateway. Match the current address, client identifier or hardware address and lease state against your equipment register. Check the printer's own network page. If you need to establish who held the address at 09:00, look for earlier lease records. Today's binding alone cannot answer for this morning.

Now check what turns the tile green. A reply to a ping and a fresh temperature sample answer different questions. Show the time of the last valid measurement beside the value. For a sensor reporting every minute, a warning after three missed intervals would have exposed the problem hours earlier.

## Give a fixed address a retirement date

A static DHCP lease can keep the address predictable for a known client. Confirm the identifier presented by the actual unit, reserve the address through the router's lease management and verify it after a controlled renewal. A device that uses a different network adapter may appear under a new identifier.

When replacing the sensor, retire its monitoring entry and review any address-based access rules before releasing the reservation. The printer shouldn't inherit permissions intended for a temperature logger. Keep device authentication at the collector even when the address is stable.

If the lease still names the sensor but the printer claims the same address, check for a manually configured address inside the dynamic pool. That case can produce alternating replies while both machines are present. Correct the allocation conflict before spending the afternoon tuning alert thresholds.

[RouterOS DHCP server and leases](https://help.mikrotik.com/docs/spaces/ROS/pages/24805500/DHCP) · [DHCP allocation and lease expiry](https://www.rfc-editor.org/rfc/rfc2131)
