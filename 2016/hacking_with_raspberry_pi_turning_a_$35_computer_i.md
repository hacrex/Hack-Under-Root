---
id: hur-2016-pi-clock
status: draft
archive_year: 2016
category: Raspberry Pi
labels:
- Raspberry Pi
- Python
- Timekeeping
description: Give a portable Raspberry Pi two clocks. Reproduce a time correction in Python and tell a long-running job from a misleading timestamp.
---

# Why the Raspberry Pi finished a two-minute check in an hour

A portable Raspberry Pi starts a file inventory at 08:00 and finishes at 09:02. The student carrying it from the lab to the office insists the whole job took two minutes.

Both statements can describe the same run. The student measured how long the task lasted. The report subtracted two readings from a clock somebody adjusted while the program was busy.

That's worth sorting out before you take a Pi into a classroom to collect maintenance records. A perfectly good list of files becomes difficult to explain when the times put your visit an hour before the office opened.

## Start with a cold board

The Raspberry Pi 3 Model B brings built-in wireless networking to the familiar board. Wireless hardware doesn't guarantee a connection at power-on. A portable installation may spend its first few minutes away from a usable time source.

On a board without a battery-backed clock, the time available at startup depends on the operating system and any saved estimate. A network time service can correct it once a connection becomes available. A small difference can be corrected gradually. A large one may produce a jump, depending on the service and its settings.

You don't need to change the Pi's time to see the consequence. Please leave the office clock alone.

## Recreate the jump on paper

Suppose the wall clock is an hour slow at the start. After one minute it advances an extra hour. One minute later the inventory finishes. Here are the two sets of readings in seconds, each with an arbitrary starting value.

```python
wall_start, wall_end = 28800, 32520
tick_start, tick_end = 430, 550
print("Wall clock difference", wall_end - wall_start)
print("Elapsed seconds", tick_end - tick_start)
```

The first result is 3,720 seconds. The second is 120. If the correction went the other way, a subtraction using the first clock could even give a negative duration.

With Python 3.3 or later, `time.monotonic()` gives you a clock suited to measuring an interval without the wall clock jumping underneath it. Use it twice in the same run. Its starting value has no useful calendar meaning.

```python
import time

started = time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
before = time.monotonic()
time.sleep(1)
elapsed = time.monotonic() - before
print(started, "duration", round(elapsed, 3))
```

Expect a duration of about one second. The scheduler can take a little longer to give the program another turn. Substitute your own read-only inventory operation for the sleep when you put this in the lab.

## What to give the person reading the report

Keep the UTC reading, a run identifier and the elapsed interval. Record whether you had confirmed the clock against a trusted reference before starting. Printing UTC removes a time zone ambiguity. It doesn't correct a clock that's wrong.

If the Pi loses power half way through, start a new run. Don't subtract a tick saved on the card from one taken after reboot. And if you must reconcile the visit with another machine's records, agree on a time check before collecting anything.

For the student, one small change settles the argument. The report can say that the job took two minutes and that the start time was unverified. Both facts are useful.

[Raspberry Pi 3 launch](https://www.raspberrypi.com/news/raspberry-pi-3-on-sale/) · [Python's clock design in PEP 418](https://peps.python.org/pep-0418/) · [Python 3.5 time reference](https://github.com/python/cpython/blob/v3.5.2/Doc/library/time.rst)
