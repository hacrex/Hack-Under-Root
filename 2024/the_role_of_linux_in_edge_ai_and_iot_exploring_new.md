---
id: hur-2024-edge-camera-traffic
status: draft
archive_year: 2024
category: Edge AI
labels:
- Edge AI
- Raspberry Pi
- Privacy
description: Calculate the bandwidth difference between images and counts, then check the less obvious places a camera application stores raw frames.
---

# What leaves a Raspberry Pi AI Camera when you only need a count?

A library wants to know how often a reading room fills up. The planning team needs one number per minute. Sending a photograph of everyone in the room every second would answer a much larger question than anyone asked.

The Raspberry Pi AI Camera uses a Sony IMX500 sensor with on-sensor inference. That gives you an option to process detections near the camera. The host application still decides what it saves, displays and sends elsewhere.

## Put a byte budget on the requirement

Assume an example application uploads a 150 kB JPEG once a second for ten hours. Using decimal units, that's 36,000 photographs and 5.4 GB of payload each day.

A 200-byte record once a minute over the same period comes to 600 records, or 120 kB before transport overhead. Sending a separate encrypted request for every tiny record adds overhead. Batching reduces it at the cost of slower updates.

Define the number first. A snapshot at the end of a minute can miss a short period of crowding. A maximum over the minute captures that peak, while an average tells the planner how heavily the room was used. Neither requires an archive of photographs.

## Check what happens when something breaks

Use a private bench scene with test objects and a suitable model. Inspect outbound payloads, local storage, temporary directories and diagnostic logging during normal operation. Disconnect the test uplink briefly. Check what the application queues and what it sends when the connection returns.

An error handler that stores a full frame for every failed upload can quietly build a photo archive. Limit the queue and remove unnecessary image capture from that path.

Compare the resulting counts with a manual tally under different lighting. If a crowded scene produces fewer detections, report the uncertainty alongside the statistic. A small payload is useful only if it still describes the room accurately.

[Raspberry Pi AI Camera architecture](https://www.raspberrypi.com/news/raspberry-pi-ai-camera-on-sale-now/)
