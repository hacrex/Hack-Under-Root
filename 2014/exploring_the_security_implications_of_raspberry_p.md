---
id: hur-2014-pi-stale-reading
status: draft
archive_year: 2014
category: Raspberry Pi
labels:
- Raspberry Pi
- Home automation
- Python
description: Give a home temperature display a way to distinguish a steady room from a stalled sensor and test it without wiring any equipment.
---

# When a Raspberry Pi dashboard keeps showing yesterday's temperature

The little green box on the kitchen wall says 24°C. It said 24°C before breakfast. It still says 24°C after lunch. Is the room remarkably comfortable, or has the Raspberry Pi stopped hearing from the thermometer?

Pulling the sensor cable out of a test setup is a good way to find out how much faith you should put in that green box. For a well-behaved display, a disconnected sensor should eventually give you a warning. A display that simply repeats its last successful answer can look reassuring all afternoon.

You can work through the problem before buying a single component.

## Follow the reading from the sensor to the screen

Suppose a small program on the Pi reads a thermometer once a minute. A second program answers requests from your browser. The two share a file containing the last temperature.

At 8:00 the first program writes 24. At 8:01 it reads another 24 and updates the file. At 8:02 the reader stops. Your browser keeps asking for the page and the second program keeps serving it. The network is up, the Pi is running and the displayed reading is quietly getting older.

A clock in the corner of the web page won't fix this. It can tell you when the browser drew the page. You need the time of the last successful measurement. Have the program that actually receives the sample record that time. A failed read should leave the last success alone.

## Try a three-minute rule

In this example the reader tolerates a couple of missed intervals. After three minutes the display marks the sample stale. The cutoff is a choice for a room display, with no claim that it's appropriate for equipment control.

Here is a Python 3 exercise you can run on a laptop. Each number is the number of seconds since the program started. The artificial clock lets you test the exact boundary without waiting.

```python
def display(value, last_ok, now):
    if last_ok is None:
        return "Waiting for first reading"
    age = now - last_ok
    if age < 0 or age >= 180:
        return "Stale reading"
    return "%s C, %s seconds old" % (value, age)

print(display(None, None, 0))
print(display(24, 60, 239))
print(display(24, 60, 240))
print(display(24, 240, 240))
```

The middle two calls differ by a second. At 239 the reading is 179 seconds old. At 240 it reaches the limit. The final call brings the same 24 back onto the screen because somebody measured it again. Comparing just the temperatures would miss that distinction.

## What happens after a power cut?

For a reader running in one Python 3.3 process, `time.monotonic()` gives you a clock suitable for measuring an interval. A correction to the wall clock won't send it backwards. Its starting point is arbitrary. Saving a value from that clock to disk and comparing it with one from the next boot is a mistake.

Start in the waiting state after a reboot. If you keep a dated history for the household, label the last recorded observation separately. That gives someone looking at the display a useful answer while the sensor warms up without pretending you've measured anything since startup.

There's one more cable worth thinking about. Disconnect the browser from the Pi and the reader can no longer send its own warning to that screen. Have the page indicate when it last heard from the Pi and mark a failed refresh visibly. Try stopping the reader and then, in a separate test, closing the web service. If the same green number survives both tests indefinitely, you still have work to do.

[Python 3.4 clock documentation](https://github.com/python/cpython/blob/v3.4.2/Doc/library/time.rst) · [Raspberry Pi Model B+](https://www.raspberrypi.com/products/raspberry-pi-1-model-b-plus/)
