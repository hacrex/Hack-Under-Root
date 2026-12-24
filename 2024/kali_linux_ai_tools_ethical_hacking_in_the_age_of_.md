---
id: hur-2024-kali-log-groups
status: draft
archive_year: 2024
category: AI
labels:
- AI
- Kali Linux
- Machine Learning
description: Group related log messages before evaluating a classifier and see why a test set of 500 rows can contain only one independent incident.
---

# Will your log classifier recognise a new incident or just yesterday's ticket number?

One faulty desktop sends 500 identical warnings to a Kali Purple training lab. Another sends three. If you shuffle the 503 rows and keep a fifth for testing, the first desktop can dominate both the lesson and the exam.

To find out whether an assistant can categorise a new support incident, assign the whole incident to one side of the split. Keep the raw event count for capacity planning. It answers a different question.

## See which records travel together

Try this example with scikit-learn 1.4. Each position represents one sanitised log event. The group names represent four incidents that an analyst has already reviewed.

```python
from sklearn.model_selection import GroupKFold

groups = ["A", "A", "A", "B", "B", "C", "D", "D"]
rows = list(range(len(groups)))
for train, test in GroupKFold(2).split(rows, groups=groups):
    seen = {groups[i] for i in train}
    held = {groups[i] for i in test}
    assert seen.isdisjoint(held)
    print(sorted(held))
```

Each incident appears in a held-out fold once. The assertion checks separation. It says nothing about whether each fold contains all the categories you want to predict. Inspect their counts before training.

## Decide what “new” means on your desk

If a recurring disk warning creates a fresh ticket every hour, ticket IDs make poor groups. Link the related alerts using the incident review. If the goal is deployment at a different branch, hold out a branch instead. For next month's queue, reserve a later time window.

Remove case numbers and resolution notes from the model inputs. Fit vocabulary and other transformations using the training portion of each split. Then report how many distinct incidents an analyst would have had to correct.

Missing the three-line incident can mean missing half the day's problems. On a row-level dashboard it barely moves the needle.

[GroupKFold in scikit-learn 1.4](https://scikit-learn.org/1.4/modules/generated/sklearn.model_selection.GroupKFold.html)
