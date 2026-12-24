---
id: hur-2021-ai-alert-precision
status: draft
archive_year: 2021
category: AI
labels:
- AI
- Security monitoring
- Machine learning
description: Calculate how rare events fill a security queue with false alarms. Compare two thresholds, review time and the effect on people locked out by mistake.
---

# An AI login detector catches 90% of incidents. Why are 999 alerts wrong?

A vendor offers a login detector that catches nine out of ten account incidents. Only one percent of ordinary sign-ins raise a false alarm. Would you let it lock accounts automatically?

Give the detector a day's work before you answer. The number of ordinary sign-ins matters more than either percentage suggests.

## Put 100,000 sign-ins through the queue

Suppose an independently reviewed sample contains 100 genuinely unauthorised sign-ins and 99,900 legitimate ones. These are illustrative figures. Assume each flagged event creates one ticket.

At 90 percent recall, the model catches 90 of the 100 bad events. At a one percent false-positive rate, it also flags 999 ordinary sign-ins. Here is the arithmetic in Python.

```python
caught = 90
missed = 10
false_alarms = 999
alerts = caught + false_alarms
print("recall", round(caught / (caught + missed), 3))
print("precision", round(caught / alerts, 3))
print("review hours", alerts * 2 / 60)
```

The output gives recall of 0.9 and precision of 0.083. Someone opening a ticket has roughly an eight percent chance of finding a real incident in this example. At two minutes per ticket, the queue consumes 36.3 staff hours.

A login event and a person are different units. One traveller retrying a connection can generate several alerts. Count affected accounts as well as events before estimating how many people a lockout policy would interrupt.

## What would you give up for a shorter queue?

Try a stricter threshold on the same labelled data. Suppose it catches 75 incidents and flags 100 legitimate sign-ins. Review falls to 175 tickets, about five hours and 50 minutes. The price is 15 additional missed incidents. Find out which 15. Missing access to a payroll administrator's account carries different consequences from a failed experiment in a training system.

Run the comparison by work pattern too. If night-shift staff repeatedly trigger the model, a low overall error rate can conceal a miserable experience for a small team. Ask who can reverse an incorrect restriction at 3 am.

Start with reviewed alerts and sample some unflagged events. A queue containing only the model's choices cannot tell you how many incidents it missed. Before giving it authority to interrupt a person's work, establish how to measure those misses and who will hear an appeal.

[Scikit-learn 0.24 classification metrics](https://raw.githubusercontent.com/scikit-learn/scikit-learn/0.24.2/doc/modules/model_evaluation.rst) · [Confusion matrix definitions](https://scikit-learn.org/0.24/modules/generated/sklearn.metrics.confusion_matrix.html)
