---
id: hur-2020-arduino-library-choice
status: draft
archive_year: 2020
category: Arduino
labels:
- Arduino
- Embedded systems
- Libraries
description: Read the Arduino build log to find a second copy of a sensor library. Check the selected header, board platform and version before changing the sketch.
---

# Which Arduino library did the compiler actually use?

You update a sensor library in Library Manager. The example in its folder uses a new function. Your own sketch still stops at “no member named” for that very function.

Ask the compiler for the path it used. A perfectly successful update can leave a second copy of the header in another directory.

## A message that looks worse than it is

Turn on verbose output during compilation in the Arduino IDE preferences. Select the board you actually use and verify the sketch without uploading it. Search the output for the header named in the sketch and the library paths near it.

Here is a shortened, invented example.

```text
Multiple libraries were found for "RoomSensor.h"
 Used: /home/lee/Arduino/libraries/RoomSensor
 Not used: /opt/arduino/libraries/RoomSensor
```

The builder made a choice. Read the `library.properties` file and header in the **used** directory. Suppose that copy is version 1.2 and the new example came from 1.4 under `/opt`. Searching the 1.4 source for the missing function proves it exists somewhere on disk. The compiler is still reading 1.2.

## Reproduce the decision with less code

Copy the smallest library example into a scratch sketch and verify it for the same board. Save the log. Move the old personal copy to a backup directory outside the library search paths, reopen the IDE and compile again. Keep local changes safe. Renaming the folder inside `libraries` may leave it discoverable.

If the selected path changes and the example builds, decide which release the project should use and record it alongside the board and platform version. Restore the earlier copy if another project depends on it, preferably in a separate build environment.

If the path was already correct, check the first compiler error and whether that function is conditionally compiled for your board architecture. Compare the board names in the two logs before changing the sketch.

Before reconnecting a pump or relay, test a known sensor input on the bench. A successful compile tells you the function exists. It won't tell you whether the new release returns degrees, tenths of a degree or an error code on a loose wire.

[Arduino library metadata](https://arduino.github.io/arduino-cli/0.10/library-specification/) · [Arduino builder diagnostics](https://support.arduino.cc/hc/en-us/articles/4406379650578-Error-Multiple-libraries-were-found)
