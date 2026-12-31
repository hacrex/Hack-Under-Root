---
id: hur-2026-local-ai-vision-models
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- Local AI
- Vision models
- OCR
description: Compare a full photograph and a close crop to find out why a vision model misses a port label even when it recognises the device.
---

# Can a local vision model read the tiny label on a router?

A model that correctly counts four Ethernet sockets can still tell you to plug the cable into the wrong one. Ask it to transcribe the letters under each socket before asking which one says WAN.

For this test, use an unplugged spare router or make a cardboard mock-up. Keep serial numbers, QR codes and Wi-Fi passwords out of the frame.

## How many pixels survive the trip?

Imagine a photograph 4,000 pixels wide. The letters are 24 pixels tall. If an image processor shrinks the entire scene proportionally to 1,000 pixels wide, each letter ends up about six pixels high. Glare across a single stroke now matters quite a bit.

A crop 1,000 pixels wide taken from the original can retain all 24 pixels of letter height. Cropping the already reduced preview can't recover those strokes. Some processors tile large images or choose a different resolution, so check the actual processor settings for your checkpoint.

## Ask three separate questions

Use the matching multimodal chat template and processor. Keep the prompt and decoding settings fixed between trials. Compare a full view, a tight crop and a second photograph with the light moved to one side.

- How many sockets are visible?
- What does each label say, from left to right? Allow “unreadable”.
- Which socket sits immediately above WAN?

Write the correct answers down from the hardware first. A crop showing just one socket might win the transcription test and make the last question impossible. Include enough of the panel to preserve the order.

If better light fixes the letters, change the capture setup before downloading a larger model. If the text is right but the position is wrong, try numbered regions and pair each region with its transcription.

Cover the label completely for the final photo. A confident “WAN” now tells you the model can guess a familiar layout. Keep the original photograph beside any machine-generated wiring instructions so a person can verify the port.

[Transformers](https://huggingface.co/docs/transformers/) · [Multimodal inputs](https://huggingface.co/docs/transformers/en/chat_templating_multimodal)
