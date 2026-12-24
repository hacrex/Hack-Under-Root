---
id: hur-2021-arduino-cloud-feedback
status: draft
archive_year: 2021
category: Arduino
labels:
- Arduino
- IoT Cloud
- Device monitoring
description: Separate a dashboard request from the output your Arduino applied. Test a disconnected board and learn when a second sensor earns its place.
---

# The Arduino IoT Cloud switch is on. Did the lamp actually light?

Tap a switch on your phone while the Arduino on your desk is unplugged. The switch can move. The LED can't.

That small experiment tells you what to call the widget. Label it **Request light**. Give the board a separate way to say what it did.

## Give each value one writer

For a bench exercise, use an Arduino IoT Cloud Thing, a compatible board with an active-high built-in LED and the generated connection sketch. Leave external equipment disconnected. Create a read/write Boolean called `requested` and a read-only Boolean called `applied`. Bind the switch to the first and a status indicator to the second.

It’s easy to read the direction backwards. Read-only means the cloud can read a value supplied by the board. A dashboard user can't directly change that property. The board can update it whenever the sketch runs.

Here's the callback to put in the generated sketch. Set `LED_BUILTIN` as an output in `setup()`, initialise it low and keep calling `ArduinoCloud.update()` in the loop.

```cpp
void onRequestedChange() {
  digitalWrite(LED_BUILTIN, requested ? HIGH : LOW);
  applied = requested;
}
```

The assignment comes after the output command. If your sketch also switches the LED off locally, put both actions in one helper and call it from both paths. Otherwise the dashboard can keep reporting the last remote request long after someone pressed the local button.

## There are still two ways to be wrong

First, unplug the board while the status indicator is on. The last reported value may remain on screen. Add a separate read-only counter that the board increments every ten seconds. Observe several updates while connected. If it stops advancing for a minute, show the last report as stale. Avoid updating a Boolean to the same value as a heartbeat when the property only reports changes.

Second, cover the LED. The callback still reports success, yet no light reaches your desk. The sketch records a software decision. A light sensor placed beside the LED could tell you whether light actually arrived. Try the test again with the room lights on to see why even that sensor needs a useful threshold.

Reconnect and watch which state the sketch applies during synchronisation. Decide how a delayed request should behave before extending the exercise beyond the bench. A lamp you can see is a good place to discover that an old request can still matter.

[Arduino IoT Cloud library 1.0 property examples](https://raw.githubusercontent.com/arduino-libraries/ArduinoIoTCloud/1.0.0/README.md) · [Arduino cloud variable permissions](https://docs.arduino.cc/arduino-cloud/things-data/cloud-variables/)
