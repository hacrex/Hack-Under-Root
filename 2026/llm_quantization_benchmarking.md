---
id: hur-2026-llm-quantization-benchmarking
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- Local AI
- Quantization
- Benchmarking
description: Compare two quantised builds on paired tasks, peak memory and time to accepted output instead of ranking them by file size.
---

# What did four-bit quantisation cost your local model in correct answers?

A smaller model file frees enough memory for a longer prompt. It also starts returning the wrong invoice total twice a day. How many extra tokens per second would make you comfortable with that trade?

Start with the errors you'll refuse to accept. A spelling correction and a wrong currency code don't belong in the same bucket just because each occupies one token.

## Keep the model underneath the same

Choose two supported quantisations derived from the same model revision. Record the tokenizer, chat template, runtime build and device placement. Keep the input, context limit, decoding settings and maximum reply length consistent. If one build spills layers to CPU, record that change. You're now comparing two deployment arrangements as well as two formats.

Use a small reviewed set of synthetic tasks. Include an invoice with a discount, a date that crosses midnight and an item code with leading zeros. Keep expected values outside the prompt.

## Read the paired results

Suppose two builds each get 47 of 50 tasks right. On opening the score sheet you find only one failure in common. Each build missed two cases the other handled correctly. Four tasks changed outcome even though the headline score stayed flat.

Now put a price on review. The smaller build saves two seconds on every task, or 100 seconds over the set. If its errors take three minutes longer to correct in total, the faster run costs the reviewer another eighty seconds.

Repeat borderline cases to check whether ordinary generation variation explains the difference. Fifty examples can expose a specific regression. They can't establish a reliable failure rate for every future workload.

## Measure the memory you can actually use

Record peak device and host memory while processing a representative long input. Weight quantisation doesn't necessarily shrink the attention cache, and a backend can use additional buffers for particular kernels.

If the smaller build stays within memory limits and passes the critical cases, test it on a limited workload with manual review. Keep the previous model, configuration and question set together so a later runtime update can be compared against the same evidence.

[Quantisation overview](https://huggingface.co/docs/transformers/main/en/quantization/overview)
