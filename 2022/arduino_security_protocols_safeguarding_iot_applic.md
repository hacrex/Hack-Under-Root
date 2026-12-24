---
id: hur-2022-arduino-duplicate-events
status: draft
archive_year: 2022
category: Arduino
labels:
- Arduino
- IoT
- Event processing
description: Trace a duplicate from the switch to the receiver. Separate contact bounce from repeated delivery with a counter and a simple bench experiment.
---

# One Arduino button press creates three records. Where should you fix it?

A visitor pushes the button on your demonstration counter once. Three entries appear on the dashboard. You could ignore every press for the next second, but what happens when two people arrive together?

Put a sequence number on each event **before** sending it. The numbers will tell you which end of the wire deserves your attention.

## Watch the button without the network

Use a spare Arduino, a momentary switch between a digital input and ground, and the internal pull-up enabled. Released reads HIGH. Pressed reads LOW. For this test, keep the output in the Serial Monitor.

Mechanical contacts can make and break several times as they settle. A loop that counts every LOW sample has a second problem. A perfectly steady press can last thousands of trips around that loop.

Keep a candidate reading, the time it last changed and the last accepted state. Each time the raw reading changes, restart the timer. Once the candidate has stayed steady for your chosen interval, accept the change. Increment the counter only on a transition from released to pressed.

Try 25 milliseconds as a starting point on the bench. Hold the button down for two seconds. The count should advance once. Release it fully and try two quick presses. If the second disappears, check whether the release stayed stable long enough to be recognised.

## Now reconnect the sender

Imagine the serial output shows event 41 once, while the dashboard receives 41 three times. The contact filter has already done its job. Check whether the receiver saved the first event but the sender missed its acknowledgement.

Use the device identity, a boot session identifier and the event number together when deciding whether you've already processed a message. A restart can send the counter back to one. Without the session, tomorrow's first visitor can quietly disappear.

Test a repeated message and a genuine second press side by side. The receiver should keep both distinct presses and acknowledge the repeated delivery without adding another visitor.

[Arduino debounce example](https://docs.arduino.cc/built-in-examples/digital/Debounce/) · [Counting state changes](https://docs.arduino.cc/built-in-examples/digital/StateChangeDetection/)
