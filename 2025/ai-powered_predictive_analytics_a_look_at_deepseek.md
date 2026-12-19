---
id: hur-2025-deepseek-forecasts
status: draft
category: AI & Emerging Tech
legacy_archive_label: August 2025
---

# AI-Powered Predictive Analytics: A Look at DeepSeek’s Role in Future Industries

A warehouse needs an estimate of tomorrow's orders before it can schedule a shift. A language model can write a persuasive account of why demand might change. How would the warehouse know whether following that explanation improves staffing?

## Start with the simplest forecast

Use last week's order count for the same weekday as a baseline. For every day in a four-week evaluation period, calculate the difference between the predicted and actual order counts. Take the absolute value before averaging so that overestimates and underestimates cannot cancel each other out.

Now give DeepSeek a narrower job. Ask it to turn a set of fictional promotion notices into a table containing the product, start date and end date. Have a reviewer check those fields. Provide the resulting promotion flag to a forecasting model and repeat the evaluation. Use only notices available on each forecast date.

## Investigate the misses

Suppose the average error improves from 20 orders to 15 but the worst shortfall doubles. A manager who must guarantee dispatch by noon might still prefer the baseline. Report the largest shortfalls alongside the average and keep the notices associated with them for review.

[DeepSeek-R1 model documentation](https://github.com/deepseek-ai/DeepSeek-R1)
