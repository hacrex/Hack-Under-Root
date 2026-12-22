---
id: hur-2016-arduino-contact
status: draft
archive_year: 2016
category: Arduino
labels:
- Arduino
- Digital inputs
- Event logging
description: Trace a bouncing switch through an Arduino input and test a short Python model before deciding how many times a cabinet door opened.
---

# One press, three events. Can you trust an Arduino door log?

The caretaker opens a cupboard once to collect a projector. By the time he gets back to his desk, your Arduino has recorded three visits.

Before asking who else has a key, look at the times. If the three entries are a few milliseconds apart, you may be counting bits of metal touching each other inside a switch.

For a cupboard monitor I'd record a change only after the new reading has held steady for a little while. You can work out what that rule buys you with a pencil, before you connect a single wire.

## A wire gives you a level

Think of a pushbutton on an Arduino Uno with one side connected to an input configured as `INPUT_PULLUP` and the other side to ground. The internal pull-up holds the input HIGH while the switch is open. Closing the switch connects the pin to ground and the input reads LOW.

What does LOW mean for the cupboard? That depends on where you fit the switch. A door can hold the button down while it's shut. Write down what you observe with the door in each position before you label the events.

For the bench exercise we'll count presses. Imagine the input starts HIGH and the button contacts briefly separate twice as they settle.

| Milliseconds | Reading |
|---|---|
| 0 | HIGH |
| 10 | LOW |
| 12 | HIGH |
| 14 | LOW |
| 16 | HIGH |
| 18 | LOW |
| 38 | LOW |

A program that logs every change from HIGH to LOW counts a press at 10, 14 and 18. Even perfect timekeeping gives you the wrong answer.

## Play the readings back

Try this with Python 3 on your computer. The values stand for samples, with 1 meaning HIGH. The twenty millisecond settling time is a choice for this example. Measure your own switch before choosing one.

```python
samples = [(0, 1), (10, 0), (12, 1), (14, 0),
           (16, 1), (18, 0), (38, 0)]
stable = candidate = 1
since = 0
for now, level in samples:
    if level != candidate:
        candidate, since = level, now
    if candidate != stable and now - since >= 20:
        stable = candidate
        if stable == 0:
            print("Press confirmed at", now)
```

You should get one line at 38. Every change starts a fresh wait. At 38 the last candidate has survived twenty milliseconds of observation. That's the confirmation time. The first physical contact happened considerably earlier.

Now change the reading at 38 to HIGH. The program stays quiet. A genuine short press could disappear along with the noise. And if you sample only twice in those twenty milliseconds, you have no idea how often the signal changed in between.

## Try the other half of the journey

A second press won't count until the program accepts a release. Append a HIGH at 60, another HIGH at 80, a LOW at 100 and another LOW at 120. You should now get a second confirmation at 120.

Test both directions on the bench. If counts look good there and go wrong only after fitting the switch, inspect the mounting and the wiring. A loose bracket can give two quite real presses as the door swings shut. A longer delay could hide the symptom for a week without fixing the cupboard.

[Arduino input modes](https://docs.arduino.cc/language-reference/en/variables/constants/inputOutputPullup/) · [Arduino debounce example](https://docs.arduino.cc/built-in-examples/digital/Debounce)
