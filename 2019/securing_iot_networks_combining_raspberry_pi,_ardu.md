---
id: hur-2019-mqtt-stale-readings
status: draft
archive_year: 2019
category: IoT
labels:
- IoT
- MQTT
- Raspberry Pi
- Arduino
description: Trace a retained MQTT message through a reconnect. Show the measurement age separately from the connection state on a Raspberry Pi dashboard.
---

# Why your Raspberry Pi shows a temperature from a disconnected Arduino

Unplug the sensor, restart the dashboard and watch a temperature pop up immediately. Has the Arduino somehow kept sending readings without power?

A broker can remember the last message on a topic. That's handy when a Raspberry Pi joins a network halfway through a reporting interval. It also makes a very convincing display of yesterday's weather.

## Follow the last good reading

Imagine an Arduino sending samples over a serial cable to a Pi. The Pi timestamps each sample and publishes it with the MQTT retain flag. An OpenWrt router carries traffic to a separate broker. A display subscribes to `store/room1/temperature`.

At 14:00 the Pi sends 24.6 degrees. At 14:01 the sensor loses power. At 14:15 the display reconnects and subscribes again. A broker holding the retained value can send 24.6 as soon as the subscription matches. The display received a message just now. The measurement is already fifteen minutes old.

Store the value and its observation time together. Here is a sample payload for immediate serial readings on a Pi with a synchronised clock.

```json
{
  "sensor": "room1",
  "celsius": 24.6,
  "observed_utc": "2019-08-12T14:00:00Z"
}
```

If the Arduino buffers samples while disconnected, a timestamp added only when the Pi receives them can be too late. Include the original sample time where available, or flag the age as uncertain.

## Pull two different plugs

On a bench system sending one sample per minute, mark the display stale after three minutes without a fresh observation. First disconnect only the sensor. The Pi can remain connected to MQTT and answer network checks, but the age should keep climbing. If it resets, find the code republishing a cached measurement with a new timestamp.

Next leave the sensor connected and disconnect the display. After five minutes, reconnect it. A fresh retained value is now useful because the Pi has kept measuring throughout the interruption.

Show both the last value and its age. Someone deciding whether to inspect a cold room needs to know whether 24.6 describes the room or the last time the equipment worked.

[MQTT 3.1.1 retained messages, section 3.3.1.3](https://docs.oasis-open.org/mqtt/mqtt/v3.1.1/mqtt-v3.1.1.html)
