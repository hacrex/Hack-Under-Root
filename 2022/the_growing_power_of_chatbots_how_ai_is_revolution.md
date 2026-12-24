---
id: hur-2022-rasa-ambiguous-intents
status: draft
archive_year: 2022
category: AI
labels:
- AI
- Rasa
- Customer Support
description: Tune Rasa's fallback classifier for two competing intents and check whether the extra question prevents costly routing mistakes.
---

# When a support bot should ask one more question

“Stop my delivery” could mean skip tomorrow's milk or cancel the subscription. A chatbot that picks the more likely interpretation every time will occasionally cancel a perfectly good customer.

Rasa's `FallbackClassifier` gives you two separate reasons to slow the conversation down. One concerns how high the leading score is. The other concerns how little separates the two best guesses.

## Two settings, three conversations

Here's an illustrative component entry for a Rasa 3.1 NLU pipeline. Place it after the intent classifier that produces the ranking.

```yaml
- name: FallbackClassifier
  threshold: 0.65
  ambiguity_threshold: 0.08
```

Suppose a classifier that produces independent scores gives “stop my delivery” 0.76 for skipping and 0.74 for cancelling. The leading score clears 0.65. The gap of 0.02 falls below 0.08 and the component returns `nlu_fallback`.

With scores of 0.61 and 0.12, the gap looks comfortable but the leading score falls short. With 0.81 and 0.10 neither test trips. These examples illustrate decision boundaries. Don't treat any of the numbers as a measured probability of keeping a customer.

## The reply has to earn the interruption

Connect the fallback intent to a dialogue rule. When the two candidates are known, offer “Skip the next delivery” and “End my subscription” alongside a way to reach support. A generic request to repeat the sentence can send the same words round the pipeline again.

Replay a labelled set of real phrasing with personal details removed. Count incorrect cancellations, useful clarifications and customers asked twice. Split those counts by language. If an entire language falls below the threshold, inspect examples and tokenization before lowering the threshold for everyone.

Keep explicit confirmation for a cancellation even when the score gap is wide. A classifier can be confidently wrong about a phrase it has never seen.

[Rasa 3.1 fallback classifier source](https://raw.githubusercontent.com/RasaHQ/rasa/3.1.0/rasa/nlu/classifiers/fallback_classifier.py)
