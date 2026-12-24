---
id: hur-2024-iot-cold-boot-clock
status: draft
archive_year: 2024
category: IoT
labels:
- IoT
- Arduino
- Networking
description: Trace a cold boot from DHCP through time synchronisation to certificate checks on a network with OpenWrt and RouterOS.
---

# Why an Arduino sensor rejects a valid certificate after a power cut

The sensor reconnects to Wi-Fi after a power cut. It gets an address and resolves the telemetry hostname. The first encrypted upload fails. A minute later the very same firmware sends a reading successfully.

Print the device's idea of the current time beside the first error. A board without a backed-up clock can start far enough in the past that a perfectly valid server certificate appears to come from the future.

## Follow the first minute of startup

Imagine a Wi-Fi capable Arduino board on a lab network with an OpenWrt access point and a RouterOS gateway. The board uses a TLS library that checks certificate validity against its system clock. Verify where that check runs on your particular board. Some network modules maintain their own clocks.

Log elapsed time since boot, address assignment, DNS completion, the first trusted clock update and the first upload result. Keep credentials out of the serial log.

A certificate has a validity interval with a start and an end. A clock reading January 1970 can fall before the start. If synchronisation completes after the first connection attempt, the automatic retry can hide the sequence on every subsequent dashboard update.

## Reproduce the delay without weakening TLS

In a controlled bench setup, start the device before its approved time source becomes available. Observe the waiting state, then restore time service. Confirm the upload succeeds only after a plausible time is established and certificate verification succeeds.

If the time stays wrong, check which resolver and gateway DHCP supplied and whether the intended time service is reachable from the sensor network. If the clock is correct, inspect the hostname, certificate chain and trust store instead.

Buffer a bounded number of samples while waiting. Keep elapsed time separate from verified wall time. A temperature recorded seconds after reboot deserves an uncertainty flag before it becomes a very convincing point on a graph from 1970.

[Certificate validity in RFC 5280](https://www.rfc-editor.org/rfc/rfc5280) · [Network Time Protocol](https://www.rfc-editor.org/rfc/rfc5905)
