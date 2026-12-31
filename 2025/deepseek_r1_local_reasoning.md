---
id: hur-2025-deepseek-r1-local-reasoning
status: draft
category: Artificial Intelligence
archive_year: 2025
description: Measure cold starts, generation speed and correct answers with Ollama. Find out whether a bigger output budget helps your local workflow.
labels:
- Local AI
- DeepSeek-R1
- Ollama
---

# Is DeepSeek-R1 fast enough for your laptop? Time a correct answer

A laptop generating 35 tokens a second can keep you waiting longer than one generating 20. The faster model might spend 900 tokens on a problem the other one finishes in 200. And if the answer is wrong, you're still sitting there with a calculator.

For a local DeepSeek-R1 trial, start with a question you can mark without asking a second model. Decide how long you'd wait before doing the job yourself.

## Name the model you actually loaded

The DeepSeek-R1 family includes distilled checkpoints built on different model families. A result for a 7B distillation tells you about that particular checkpoint and runtime. Record the model ID, quantisation, available RAM, GPU memory and Ollama version. Check the upstream model card and licence for the specific variant.

For this example install Ollama, start the local service and make sure you have room for the download. Run `ollama pull deepseek-r1:7b` while connected. Check `ollama show deepseek-r1:7b` and `ollama list` before disconnecting. The on-disk size leaves out working memory for the context and runtime.

## Send a job with an answer key

A courier can carry 24 cartons per trip. Moving 257 cartons takes eleven trips, with seventeen cartons on the last one. The following example uses curl and jq against the local Ollama API.

```bash
curl -fsS http://localhost:11434/api/generate \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "deepseek-r1:7b",
    "prompt": "Move 257 cartons, 24 per trip. Give the minimum trip count and the load on the last trip.",
    "stream": false,
    "options": {"num_predict": 512, "temperature": 0.6}
  }' > trial.json
jq '{response, done_reason, eval_count,
  load_s: (.load_duration / 1e9),
  total_s: (.total_duration / 1e9),
  tokens_s: (if .eval_duration > 0
    then .eval_count * 1e9 / .eval_duration
    else null end)}' trial.json
```

The duration fields arrive in nanoseconds. A hypothetical 240 generated tokens in twelve seconds gives 20 tokens per second. If the total is 21 seconds and loading accounts for eight, improving generation alone leaves a big part of the first wait untouched.

## Change just the output limit

Repeat the request while the model is resident. Run several trials with a 128-token limit and again with 512. A response that ends before it gives both numbers is incomplete. Count it even when the opening lines look promising.

Try 240 cartons next. Ten full trips leave 24 cartons on the final trip, although the division remainder is zero. That small change catches a surprisingly easy mistake in the answer key too.

Record how many complete, correct answers arrive inside your time budget. Run the same questions against a conventional instruction model. If all you need is carton arithmetic, keep the calculation in code. Use the trial to learn what your laptop can sustain before giving the model a task that's harder to grade.

[DeepSeek-R1 checkpoints](https://github.com/deepseek-ai/DeepSeek-R1) · [Ollama 7B model details](https://ollama.com/library/deepseek-r1:7b) · [Ollama API and timing fields](https://github.com/ollama/ollama/blob/v0.6.6/docs/api.md)
