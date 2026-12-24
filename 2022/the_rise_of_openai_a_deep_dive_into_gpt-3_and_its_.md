---
id: hur-2022-gpt3-example-order
status: draft
archive_year: 2022
category: AI
labels:
- AI
- GPT-3
- Prompt Design
description: Run a paired few-shot classification experiment that separates prompt order effects from ordinary variation between requests.
---

# Does GPT-3 classify a ticket differently if you reverse the examples?

A support team gives GPT-3 four labelled tickets and asks for a queue name. It sends “Paid twice and still locked out” to Billing. A colleague swaps the order of the examples and gets Access.

Before arguing over which answer sounds right, decide who should take the first call. If nobody on the team agrees, you've found a missing routing rule.

## Write the smallest useful experiment

For this exercise a confirmed duplicate payment goes to Billing first, even when access is blocked. Give the model the rule, a fixed list of allowed labels and a few examples. Use invented tickets so the experiment contains no customer records.

```text
Return one queue name. Duplicate payments go to Billing first.
Forgot my password -> Access
Charged twice for one order -> Billing
Invoice has the wrong address -> Billing
My account is locked -> Access
Paid twice and still locked out ->
```

Keep the instruction and final line in place. Reverse just the four completed examples. Keep the model identifier, sampling settings and output limit fixed. Run both versions more than once and save the raw completions. Count an explanation instead of a single allowed label as a formatting failure.

## Read the disagreements

Suppose both prompts get 18 of 20 tickets right but miss different pairs. That's four tickets whose route changes under a harmless edit, even though the headline scores are identical. Check repeated runs of the unchanged prompt too. If those move just as often, you haven't isolated an order effect.

Separate single-issue tickets from requests with two problems. A stable failure on “I was charged twice” suggests a different issue from a split decision on a mixed request. Add an explicit handoff route for unresolved cases and reserve fresh tickets for the next evaluation.

For a rule as clear as a verified duplicate payment, the billing system may already have the answer. Let the application route that case directly and spend model calls on the messages that still need interpretation.

[GPT-3 and few-shot learning](https://openai.com/index/language-models-are-few-shot-learners/)
