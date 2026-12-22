---
id: hur-2018-arduino-serial-frames
status: draft
archive_year: 2018
category: Arduino
labels:
- Arduino
- Serial communication
- IoT
description: Build a bounded line reader for an Arduino sensor. Follow split messages, oversized lines and a missing newline without accepting partial readings.
---

# Why an Arduino sometimes reads 250 as 2 and 50

Your sensor sends `250` once a second. The display occasionally flashes `2` and then `50`. If the digits look familiar, check where your sketch decides a reading ends.

`Serial.available()` tells you how many bytes are waiting right now. The first digit can arrive while the other two are still on the wire. Even a perfectly reliable cable can produce this symptom.

## Give a reading an ending

For a bench test, agree on one to three decimal digits followed by a line feed, with a maximum value of 999. Use an Uno with the Serial Monitor set to 9600 baud and Newline. This illustrative sketch echoes complete readings. Leave any actuators disconnected.

```cpp
unsigned int value = 0;
byte digits = 0;
bool bad = false;

void setup() {
  Serial.begin(9600);
}

void loop() {
  if (!Serial.available()) return;
  int c = Serial.read();
  if (c == '\n') {
    if (!bad && digits) Serial.println(value);
    value = 0;
    digits = 0;
    bad = false;
  } else if (c < '0' || c > '9' || digits == 3) {
    bad = true;
  } else if (!bad) {
    value = value * 10 + c - '0';
    ++digits;
  }
}
```

Send `250`. The first pass stores 2. The next two turn it into 25 and 250. Only the newline earns a reply. If every entry disappears, check whether the monitor adds a carriage return too. This reader deliberately rejects that extra character.

## Why the fourth digit spoils the whole line

Try `10005` followed by a fresh line containing `7`. Only 7 should come back. A reader that simply emptied its buffer on the fourth digit might accept the leftover 5 as a new message. The `bad` flag keeps the rest of the line out.

There is still a way to get a plausible wrong answer. Lose the newline between `2` and `50` and the receiver sees a perfectly legal 250. For a sensor where that matters, add a sequence number and a way to check the complete record. Put an age limit on the last good reading too. A silent cable should never leave a stale measurement labelled live.

[Arduino serial buffer](https://docs.arduino.cc/language-reference/en/functions/communication/serial/available/) · [Reading one byte](https://docs.arduino.cc/language-reference/en/functions/communication/serial/read/)
