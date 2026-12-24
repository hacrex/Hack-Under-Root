---
id: hur-2024-grok-one-memory
status: draft
archive_year: 2024
category: Local AI
labels:
- Local AI
- Grok
- GPUs
description: Estimate the storage and device memory for Grok-1 and understand why activating two experts doesn't divide the checkpoint by four.
---

# Can you load Grok-1 on a local GPU? Start with the weight budget

The Grok-1 model has eight experts and uses two per token. It's tempting to divide the download size by four, compare that figure with the GPU in your workstation and start the transfer.

Different tokens can select different experts. A system that keeps the model resident has to make the other experts available as well. The amount of work for one token and the amount of memory for the model answer different questions.

## Do the arithmetic before downloading

The open Grok-1 release lists 314 billion parameters. Here's a rough lower bound for raw weights at three hypothetical storage widths. This calculation makes no claim that the released JAX example supports each format.

```python
parameters = 314_000_000_000
for bits in (16, 8, 4):
    size = parameters * bits // 8
    print(bits, round(size / 1e9, 1), round(size / 2**30, 1))
```

At 16 bits the weights alone take 628 GB, about 584.9 GiB. Even a theoretical four-bit representation takes 157 GB, about 146.2 GiB. A single 24 GiB card can't hold that representation.

Scale factors, uncompressed layers, runtime buffers and the attention cache add to the total. Loading a checkpoint can also require temporary host memory beyond its final device footprint.

## Would more cards solve it?

Eight 24 GiB cards advertise 192 GiB in aggregate. That figure only helps if the runtime can split the required tensors appropriately and the busiest device has room for its share. Communication between devices and moving experts from host memory can dominate response time.

Before reserving hardware, check the actual checkpoint format, loader, sharding support and target context length. For a first local experiment with expert routing, choose a smaller supported model that fits the machine and measure peak memory while generating a response. The cheapest failed download is the one you can rule out on paper.

[xAI Grok-1 reference implementation](https://github.com/xai-org/grok-1)
