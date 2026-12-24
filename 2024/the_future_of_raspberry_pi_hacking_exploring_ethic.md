---
id: hur-2024-pi-ai-kit-latency
status: draft
archive_year: 2024
category: Edge AI
labels:
- Edge AI
- Raspberry Pi
- Performance
description: Measure camera-to-screen delay on a Pi 5 and separate inference speed from waiting frames, preprocessing and display work.
---

# The Raspberry Pi AI Kit runs inference in 20 ms. Why is the display half a second behind?

A box disappears from the workbench. The outline on the monitor keeps floating in mid-air for half a second. The inference timer looks excellent. How old was the image that went into the accelerator?

The Raspberry Pi AI Kit pairs a Pi 5 with a Hailo accelerator through the M.2 HAT+. Moving supported inference work off the CPU changes one stage of the camera pipeline. The camera, preprocessing, queue and renderer still have clocks of their own.

## Put a frame number beside every timer

For a bench test, use a fixed camera and a coloured card. Record the same frame identifier at capture, preprocessing start, inference submission, completion and display. Use comparable timestamps from a monotonic clock. If the camera exposes a different clock, establish the offset before subtracting readings.

Consider illustrative timings of 12 ms preparing a frame, 20 ms for inference and 18 ms for drawing. With serial processing that totals 50 ms per frame, or twenty frames per second. A camera delivering thirty frames per second adds ten waiting frames each second if the queue accepts everything.

After one second a newly arrived frame may have ten frames ahead of it. At 50 ms each, that's half a second of waiting before its own processing begins. The 20 ms inference figure can be completely accurate.

## Which frames can you afford to lose?

For a live preview, try a bounded queue that keeps the newest waiting frame. Compare displayed frame age, throughput and dropped-frame count. For counting every box on a belt, dropping a frame could hide a whole item. Slow the input or increase sustained processing capacity instead.

A pipelined implementation may overlap stages, so measure the actual output rate before adding timings together. Film the moving card and display together to catch latency outside the software timestamps. That final check measures what the operator sees.

[Raspberry Pi AI Kit hardware](https://www.raspberrypi.com/products/ai-kit/)
