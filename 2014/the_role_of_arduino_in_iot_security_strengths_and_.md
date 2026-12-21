---
id: hur-2014-arduino-millis
status: draft
archive_year: 2014
category: Arduino
labels:
- Arduino
- IoT
- Embedded systems
description: Test an Arduino Uno heartbeat timer across the millis rollover with four numbers and a short program. No need to wait seven weeks.
---

# Will an Arduino door monitor still keep time after 50 days?

Suppose a door monitor sends an “I'm alive” message every five seconds. The office PC records the last message it received and complains when the board falls silent. Then, seven weeks after you install it, the message log starts filling up far faster than it should.

Before replacing the board, check how your sketch decides that five seconds have passed. An Arduino Uno can keep running while the number returned by `millis()` goes back to zero. A perfectly good clock can make a poor appointment book.

## Put the last five seconds under a microscope

On the Uno the counter is an unsigned long, 32 bits wide. That gives it 4,294,967,296 possible values. Divide by a thousand for seconds and then by 86,400 for days. The counter comes round again in about 49.7 days.

Imagine the previous message went out when the counter read 4,294,965,000. Add the five-second interval and the mathematical result is 4,294,970,000. The board can only keep the low 32 bits. The appointment you just wrote in its diary reads 2,704.

Now let one second pass. The counter reads 4,294,966,000. Is that greater than 2,704? Certainly. Is the next message due? You've still got four seconds to wait.

That's the trap in comparing the current reading with a future deadline using an ordinary greater-than test.

## Measure the interval already travelled

Store the last reading and subtract it from the current one using unsigned arithmetic of the same width. The subtraction wraps in the same number space as the counter.

Here's a small C program for a desktop compiler. It uses an explicit 32-bit type because an unsigned long on a desktop can be wider than the Uno's. Save it as timer.c.

```c
#include <stdint.h>
#include <stdio.h>

int main(void) {
    uint32_t last = 4294965000U;
    uint32_t readings[] = {4294966000U, 0, 2703, 2704};
    for (int i = 0; i < 4; ++i) {
        uint32_t elapsed = readings[i] - last;
        printf("%lu %s\n", (unsigned long)elapsed,
               elapsed >= 5000U ? "due" : "wait");
    }
    return 0;
}
```

```bash
cc -std=c99 -Wall timer.c -o timer
./timer
```

Read the four intervals in order. You should get 1,000, 2,296, 4,999 and 5,000 milliseconds. Only the last reading earns a message. In the sketch, take the current time once per pass and set the last-send time to that reading when you send.

## What the heartbeat still can't tell you

The subtraction works when you check often enough that the true elapsed interval hasn't gone all the way around the counter. A restart is a different event. A board that loses power starts a new time history. Initialise the timer again at startup and let the PC record that restart separately if you need it in the log.

Finally, unplug just the door sensor on a harmless bench setup. A program that sends an unconditional heartbeat may carry on cheerfully. The PC now knows the board is alive and knows very little about the door. Report sensor health separately wherever your circuit can detect it. An unknown door state deserves its own label.

[Arduino 1.0.6 timer implementation](https://github.com/arduino/Arduino/blob/1.0.6/hardware/arduino/cores/arduino/wiring.c#L41) · [Arduino millis reference](https://docs.arduino.cc/language-reference/en/functions/time/millis/)
