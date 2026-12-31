---
id: hur-2026-local-ai-multi-user-inference
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- Local AI
- Inference
- Capacity Planning
description: Compare short chats with large document jobs and use queue time, first-token latency and completion rates to set fair limits.
---

# One long document makes everyone wait. How should a shared local AI server queue work?

Three developers ask for one-line explanations. A fourth uploads a manual. The server reports its best token throughput of the day, and the three developers abandon their chats.

Total throughput rewards a busy worker. People waiting for the first word have a different measure of success.

## Run a mixed workload

Use an authenticated test endpoint with synthetic prompts. Establish how long a short chat takes alone. Then start one large document request and submit the same short questions at known offsets. Record arrival, admission, first token and completion for each user.

Say a short request normally starts in 0.8 seconds. During the document job it starts in 9.8 seconds, with nine seconds spent waiting for admission. Faster decoding after admission would do very little for the user who left at five seconds.

Look at the opposite result too. If admission stays quick but first-token time grows, inspect how the runtime schedules prompt processing alongside ongoing generation. Large prompts can consume substantial compute before producing anything visible.

## A request count hides the size of the work

A quota of four concurrent requests lets one person submit four documents of 20,000 tokens each. Another user may send four questions of 100 tokens each. The count is identical. The offered input differs by a factor of two hundred.

Try a per-user concurrency limit alongside an input budget, an output cap and a separate queue for bulk work. If the runtime supports chunked prompt processing, compare it with the original schedule. Keep the workload identical between trials.

Check that a large job still finishes. Giving short requests absolute priority can leave batch users waiting forever. Reserve a share of capacity or let older jobs move forward over time.

Count rejected and abandoned requests alongside completed ones. Keep conversation storage and access checks separate from scheduling. Two users sharing compute should never need to share a conversation history.

Pick the configuration that meets the short-chat target while completing a known document batch by its deadline. Publish both numbers on the same dashboard.

[vLLM](https://docs.vllm.ai/) · [Serving metrics](https://docs.vllm.ai/en/v0.20.0/design/metrics/)
