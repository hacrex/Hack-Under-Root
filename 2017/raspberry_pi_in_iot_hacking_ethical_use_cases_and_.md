---
id: hur-2017-pi-usage
status: draft
archive_year: 2017
category: Raspberry Pi
labels:
- Raspberry Pi
- Python
- Privacy
description: Build a local counter for a workshop help desk. Compare a list of button presses with fifteen-minute totals and find what each can tell you.
---

# A Raspberry Pi can count requests without keeping a list of visitors

The college wants to know when to put a second volunteer at the workshop help desk. A student offers to build a Raspberry Pi camera that photographs the queue every minute.

I'd start with a button on the volunteer's side of the desk. Press it once when somebody asks for help. At closing time the organiser gets a little table of busy periods. Nobody has to sort through several hundred photographs of people who came in to repair a bicycle.

There's a useful IoT lesson here. The sensor you leave out can save you more trouble than the software you put in.

## What exactly are you counting?

Agree on a request before you start. A visitor asking for a pump and coming back later for a spanner makes two requests. The same visitor repeating a question because the room is noisy probably makes one. Have the volunteers settle the awkward cases during a practice session.

A Raspberry Pi with a momentary button and GPIO Zero can call a Python function when the button is pressed. For the first trial you can leave the board in its box. Feed a few invented times to the function and check the accounting with the person who'll use it.

```python
from collections import Counter

totals = Counter()

def record(hour, minute):
    quarter = (minute // 15) * 15
    totals[(hour, quarter)] += 1

for minute in (2, 7, 14, 15, 17, 18, 20, 23, 26, 28):
    record(10, minute)

for (hour, minute), count in sorted(totals.items()):
    print("%02d:%02d" % (hour, minute), count)
```

The first line should read `10:00 3` and the second `10:15 7`. A request at exactly fifteen minutes belongs to the second interval. The counter remembers the totals. It has no field for a name, photograph or device address.

## Are seven requests too many?

If each takes three minutes, seven requests bring 21 minutes of work into a fifteen-minute period. Even with no queue at the start, one volunteer owes the room at least six minutes of work by the end. If each request takes a minute, the same count tells a different story.

The totals also lose the order of events. Seven people arriving together will notice a queue that seven people spaced two minutes apart might never see. Ask the volunteer for a simple observation at the end of the interval. Was anybody still waiting?

## Before the next Saturday

Run a rehearsal with a paper tally alongside the button. Check for missed presses and accidental double counts. Start a new set of totals for each day and save completed intervals locally. The short example keeps everything in memory and loses it when the program stops.

Tell visitors what the button records and who sees the figures. Keep the data only as long as the staffing decision needs it. Even a small count can give away a visit if only one person is booked for a particular time.

If the organisers later ask how many *different* people came, tell them the counter can't answer. That was a useful decision you made before you connected the first wire.

[GPIO Zero 1.3.1 button examples](https://gpiozero.readthedocs.io/en/v1.3.1/recipes.html) · [FTC recommendations on limiting IoT data collection](https://www.ftc.gov/news-events/news/press-releases/2015/01/ftc-report-internet-things-urges-companies-adopt-best-practices-address-consumer-privacy-security)
