---
id: hur-2020-pi-telemetry-replay
status: draft
archive_year: 2020
category: Raspberry Pi
labels:
- Raspberry Pi
- Python
- IoT testing
description: Replay a handful of temperature readings through a local Python alarm. Catch duplicate and missing samples before wiring a Raspberry Pi test bench.
---

# Test a Raspberry Pi sensor alarm before buying the second sensor

You want a Raspberry Pi to raise an alarm after three hot readings in a row. The sensor reports once a minute. At 10:01 the network delivers the same reading twice. Should the alarm go off a minute early?

Decide what counts as a new measurement before connecting a buzzer. A short file of invented readings is enough to test the rule.

## Give every measurement a minute number

Use Python 3 on the Pi or a development laptop. For this bench exercise a hot reading means 30 degrees or higher. The sender assigns each reading a minute number starting at zero. Ignore repeats and late arrivals. A gap breaks the run.

```python
samples = [(0, 31), (1, 32), (1, 32),
           (3, 33), (4, 31), (5, 30)]
last = None
run = 0
for minute, temp in samples:
    if last is not None and minute <= last:
        continue
    if last is None or minute != last + 1:
        run = 0
    run = run + 1 if temp >= 30 else 0
    last = minute
    if run == 3:
        print("alarm at minute", minute)
```

Expect one alarm at minute 5. The second copy of minute 1 earns no credit. Minute 2 never arrived, so the reading at minute 3 starts a fresh run. Using equality at the end prevents a fourth hot minute from sending another notification.

Insert `(2, 31)` just before minute 3 and repeat. Now the first three minutes qualify and the alarm fires at minute 2. Change that inserted value to 29 and watch the alarm move back to minute 5.

## Silence is a separate fault

Leave the input empty. The loop prints nothing. A perfectly cool room and a disconnected probe can therefore look identical to the person waiting for an alarm. Add an independent timer for missing data before using a live sensor.

A rebooting sender that starts numbering at zero creates another problem. The receiver may discard every new sample as old. Record a new session identity on restart and test that transition separately. Keep this exercise on the bench until you've decided how to handle both failures.

[Python 3 control flow](https://raw.githubusercontent.com/python/cpython/v3.8.3/Doc/tutorial/controlflow.rst)
