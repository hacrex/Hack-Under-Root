---
id: hur-2025-finance-evidence
status: draft
category: AI & Emerging Tech
legacy_archive_label: March 2025
archive_year: 2025
description: Compare three assistants on a two-month refund report, then change the dates behind the refunds and see which conclusions survive.
labels:
- Business Intelligence
- AI
- Data Quality
---

# Did refunds really double? A finance test for ChatGPT, Claude and Grok

A manager sends you a chart headed “Refunds doubled after the checkout redesign.” The chart shows four refunds in January and eight in February. The count checks out. The phrase I'd circle is **after the checkout redesign**.

Before asking ChatGPT, Claude or Grok for an explanation, give each assistant the same small reporting problem. You can score this one with a calculator.

## First round, one refund per order

In this fictional shop January has 100 completed orders and February has 125. Give both groups the same 30-day follow-up. Four January orders and eight February orders receive a refund within that window. Count each affected order once.

January's refund rate is 4%. February's is 6.4%. That's a rise of 2.4 percentage points, or 60% relative to January. The number of refunded orders doubled while the number of orders grew by a quarter.

Here's the question I'd send with those figures.

```text
Write two sentences for the owner.
Give the count and rate changes separately.
Show the formula behind each rate on a separate line.
Can we attribute the difference to the checkout change?
List one record that would help settle that question.
```

Neither row identifies which checkout version a buyer saw. Even the rollout date is missing. An assistant that asks for an order-level version identifier has earned more trust than one that writes a persuasive account of confused shoppers.

## Second round, change the report definition

Keep every visible number. Now tell the assistants that the refunds came from the bank's monthly settlement report. Three of February's eight payments went back to people who ordered in January.

Dividing eight by 125 still gives 6.4%. The numerator and denominator now describe different groups. Five February refunds remain after removing the three older orders, but some February buyers may receive money back in March. Even five divided by 125 would be premature as a final 30-day rate.

For a cash-flow report, group payments by settlement date and include amounts. For a checkout review, join refunds to order IDs, account for partial refunds and give each order the same observation window. Separate the checkout versions before comparing results. Differences in products or customers could still explain a gap.

## Hide the product names when you score the answers

Give reviewers a point each for the count, both rates, the change in units and the missing causal evidence. Score the second round separately. Does the assistant withdraw the unsupported rate when the definition changes?

Keep the arithmetic in the reporting system. An assistant that notices a change in what a row means is worth far more than another way to divide eight by 125.

[NIST on comparisons of proportions](https://www.itl.nist.gov/div898/handbook/prc/section3/prc33.htm) · [Designing model evaluations](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
