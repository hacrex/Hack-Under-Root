---
id: hur-2017-serial-records
status: draft
archive_year: 2017
category: Arduino
labels:
- Arduino
- Raspberry Pi
- Serial communication
description: Reassemble short serial readings in Python. Handle a split number, two lines in one read and a line that never finishes without inventing sensor data.
---

# The Arduino sent 247. Why did the Raspberry Pi record 24 and 7?

The display on the bench shows a steady 247. The Raspberry Pi's file contains 247, 247, 24, 7, 247. Somebody orders a replacement sensor.

Keep the receipt. A perfectly good sensor can produce that file when the program on the Pi treats every read from the serial port as a complete measurement.

## The boundary has to travel with the number

Suppose an Arduino sketch sends an integer using `Serial.println(value)` over a USB serial connection. With the usual decimal output, the number 247 travels as three characters, followed by a carriage return and a newline.

A program reading the port sees a stream of bytes. It can receive the first two digits before a timeout, the third digit with the line ending on its next read, and several complete lines later when it catches up. A USB cable doesn't promise to deliver one Python string for each call the Arduino made.

For this small monitor, agree that each reading has one to three decimal digits and ends in a newline. Allow a single carriage return immediately before the newline. The example uses a harmless bench counter with values from 0 to 999.

## Make the fault repeatable without either board

Run this with Python 3. The list stands in for separate reads. The same rules apply whether the data arrives in one piece or a dozen.

```python
chunks = [b"24", b"7\r\n248\r\n", b"bad\n", b"12345\n9\n", b"25"]
line = bytearray()
overflow = False

for chunk in chunks:
    for byte in chunk:
        if byte == 10:
            value = line[:-1] if line.endswith(b"\r") else line
            if not overflow and 1 <= len(value) <= 3 and value.isdigit():
                print("Reading", int(value))
            else:
                print("Rejected line")
            line = bytearray()
            overflow = False
        elif len(line) < 4:
            line.append(byte)
        else:
            overflow = True
```

Expect 247 and 248, two rejected lines and a reading of 9. The last 25 produces no reading. It's sitting in the buffer waiting for the rest of its line.

The four-byte limit leaves room for three digits and the optional carriage return. Once a line grows too long the program discards the excess and waits for the next newline. If it simply started again at the fifth character, the tail of a damaged message could become a perfectly respectable new reading.

## Change where the cable appears to pause

Replace the list with a single chunk containing the same bytes. Then try one byte per chunk. The accepted values should stay the same. Add a final newline and the waiting 25 should finally appear.

On a real Pi, check the selected serial port and both ends' speed settings. Give an unfinished line a sensible deadline. On a disconnect, discard the partial record and resynchronise at a line boundary before accepting fresh data. Count rejected lines separately from valid zeroes.

A number that fits the format can still be wrong. If the display says 247 and the complete, correctly framed record consistently says 742, go back to the sketch and the sensor. Now you've earned a look at that receipt.

[Arduino Serial.println](https://docs.arduino.cc/language-reference/en/functions/communication/serial/println/) · [pySerial reads and timeouts](https://pyserial.readthedocs.io/en/latest/pyserial_api.html)
