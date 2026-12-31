---
id: hur-2025-llama-cpp-cpu-inference
status: draft
category: Artificial Intelligence
archive_year: 2025
labels:
- Local AI
- llama.cpp
- CPU Inference
description: Compare prompt processing and generation rates, then choose a CPU thread count for the length of answer you actually need.
---

# How many CPU threads should llama.cpp use on a laptop?

A laptop with eight cores and sixteen logical CPUs gives you an obvious first guess for `--threads`. Try sixteen. Then try eight and four before you save that setting.

Generating a token involves reading a great deal of model data. Extra workers can run out of memory bandwidth to share. Processing a batch of input tokens has a different mix of work. The fastest configuration can change with the length of the question.

## Give both phases a turn

Use a compatible llama.cpp build containing `llama-bench` and a GGUF file you're authorised to run. Check the options printed by your build. This illustrative CPU test requests no GPU layers and repeats each case five times.

```bash
for t in 4 8 16; do
  llama-bench -m ./model.gguf -ngl 0 -t "$t" -p 512 -n 128 -r 5
done
```

Keep the laptop plugged in and record the build, model file, quantisation and power mode. Look for prompt processing and token generation rows, commonly labelled `pp512` and `tg128`. Check the reported backend as well. A different backend changes the comparison.

## Put the rates back into seconds

Imagine eight threads give 160 prompt tokens per second and 16 generated tokens per second. Sixteen threads give 200 and 12 respectively. For 512 input tokens and 128 output tokens, the rough eight-thread budget is 3.2 plus 8 seconds. Sixteen threads need 2.56 plus about 10.67 seconds.

Now shorten the answer to eight tokens. The estimates become 3.7 and 3.23 seconds. The configuration you rejected for a long reply looks quite sensible for a short label.

These are estimates from separate tests. They exclude loading, queueing and the effect of a growing conversation. Repeat your real prompt with both settings, then reverse the order after the laptop warms up. If the second run always loses, inspect clock speeds and cooling before deciding that another thread count is the answer.

[llama.cpp project](https://github.com/ggml-org/llama.cpp) · [Benchmark flags](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)
