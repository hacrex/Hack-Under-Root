---
id: hur-2023-mqtt-traffic-counts
status: draft
archive_year: 2023
category: IoT
labels:
- IoT
- MQTT
- OpenWrt
description: Use message identities and coverage windows to separate repeated MQTT deliveries from extra traffic at a junction.
---

# Did traffic double or did the Arduino gateway reconnect?

A traffic counter sends one total per minute through an OpenWrt gateway. The mobile connection drops for three minutes. When it returns, the dashboard shows a rush-hour spike at a junction that's normally quiet.

Before you change the signal timing, ask which clock put those cars in that minute.

## Four messages can describe two minutes

Take this fictional extract from an Arduino counter. Each record contains a device, a boot identifier, a sequence number, the start of the measurement window and the vehicle count.

```text
east a7 41 08:10 12
east a7 42 08:11  9
east a7 41 08:10 12
east a7 42 08:11  9
```

All four arrive at 08:13. Summing by arrival time puts 42 cars in one minute. Grouping by observation time and keeping one copy of each identity gives 12 and nine. The gap at 08:12 still needs an explanation.

MQTT quality of service level 1 allows repeated delivery. A client may retry when an acknowledgement is lost. Applications can also repeat a batch when replaying a local buffer. A broker packet identifier has a limited lifetime, so give the observation its own stable identity before placing it in that buffer.

## Pull the connection during a bench test

Feed the counter a known sequence of pulses. Interrupt the lab uplink, reconnect and compare the stored observation IDs with the expected set. Repeat with a device restart. A counter that begins again at one needs a new boot identifier, or genuine observations may look like repeats.

If two records share an identity but disagree on the count, quarantine the pair for inspection. Silently choosing the larger number makes every such fault increase traffic.

Show coverage beside the chart. Two reporting minutes out of three give you 21 observed cars. A missing interval is still missing, even when the line chart would look tidier with a zero.

[MQTT 3.1.1 delivery guarantees](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/os/mqtt-v3.1.1-os.html)
