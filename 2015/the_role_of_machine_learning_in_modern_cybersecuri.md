---
id: hur-2015-ml-alerts
status: draft
archive_year: 2015
category: Machine learning
labels:
- Machine learning
- Security monitoring
- Statistics
description: Count the good and bad messages behind a 99% accuracy figure. Use Python to see how a rarer event changes the value of an alert.
---

# A 99% accurate security classifier can still send you 99 false alarms in 100

An engineer offers your mail team a classifier that gets 99 out of every 100 decisions right. The person reviewing the alerts says about 99 out of every 100 warnings are wrong.

Both can be right on exactly the same day's mail. They're dividing by different numbers. Before you decide whether to put the classifier in charge of a quarantine folder, ask for four counts.

## One day at a fictional mail desk

Suppose a company receives 100,000 messages. After an independent review, 100 are known to be harmful. The system catches 99 of those and flags one per cent of the ordinary mail by mistake. These are teaching figures, with convenient round numbers.

| Actual mail | Flagged | Left alone |
|---|---:|---:|
| Harmful | 99 | 1 |
| Ordinary | 999 | 98,901 |

The correct decisions are the 99 harmful messages caught and the 98,901 ordinary messages left alone. That's 99,000 out of 100,000. The advertised accuracy checks out.

Now sit in the reviewer's chair. There are 1,098 flagged messages. Only 99 are harmful. That's about nine genuine warnings in every hundred. The other 91 are ordinary mail.

So where did the 99 false alarms in the headline come from? Give the same classifier a quieter day.

## Change only the frequency

Try this short Python 3 calculation. It uses expected counts and assumes the two rates stay the same. It doesn't train a model or read any mail.

```python
for harmful in (100, 10):
    ordinary = 100000 - harmful
    caught = harmful * 0.99
    false_alarms = ordinary * 0.01
    precision = caught / (caught + false_alarms)
    print(harmful, round(100 * precision, 2))
```

The first line gives 9.02 per cent. On the second it falls to about 0.98 per cent. Over many days with only ten harmful messages each, roughly 99 of every 100 warnings will be false alarms. Fractional messages in the calculation are averages across days.

The proportion of harmful mail you catch is called recall. The proportion of warnings that turn out to be genuine is precision. In this example recall stays at 99 per cent. Precision moves because the much larger pile of ordinary mail keeps supplying false alarms.

## How expensive is a wrong answer?

At thirty seconds per decision the first day's queue takes nine hours and nine minutes to review. One person on an eight-hour shift can't finish it even if they skip lunch.

A stricter score threshold might cut that queue. Ask how many genuine cases disappear with it. If the next setting catches 92 harmful messages and produces 100 false alarms, the queue falls to 192. Review now takes 96 minutes, but eight harmful messages get through instead of one.

Test the settings on a later stretch of mail with a realistic mix. Review a sample of the unflagged messages as well. If the only examples anyone labels are the warnings, the missed messages never get a vote.

[Stefan Axelsson on the base-rate problem](https://www.cerias.purdue.edu/apps/reports_and_papers/view/2815/) · [Journal paper on intrusion detection](https://doi.org/10.1145/357830.357849)
