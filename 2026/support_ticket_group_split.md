---
id: hur-2026-support-ticket-group-split
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- Machine learning
- Evaluation
- Support automation
description: Test a ticket classifier on unseen customers with GroupKFold. Measure how account overlap can flatter a random split and what a fair comparison needs.
---

# Did your AI ticket router recognise the problem or the customer?

Suppose a support team reports 98% routing accuracy on held-out tickets. Its first new customer sends a hundred requests and thirty land in the wrong queue. Before retraining, ask what was actually held out.

A customer often repeats the same email footer, product name and internal abbreviations. A classifier can learn that “North Depot” usually means printer support. That might be useful for tomorrow's mail from North Depot. It tells you little about the first ticket from a new warehouse.

## Make the overlap visible

Imagine four customers with two tickets each. Put the first ticket from each customer in training and the second in testing. All four test tickets are new. All four customers are familiar.

Try the same eight rows with scikit-learn's GroupKFold.

```python
from sklearn.model_selection import GroupKFold

accounts = ["A", "A", "B", "B", "C", "C", "D", "D"]
rows = list(range(len(accounts)))
splitter = GroupKFold(n_splits=2)
for train, test in splitter.split(rows, groups=accounts):
    known = {accounts[i] for i in train}
    unseen = {accounts[i] for i in test}
    assert known.isdisjoint(unseen)
    print(sorted(known), sorted(unseen))
```

Each fold now tests two entire accounts. The code checks the boundary. It doesn't train a classifier or produce the hypothetical 98% score.

## Run the comparison your deployment needs

Keep the features, model and label definitions fixed. Fit any learned vocabulary and preprocessing on each training fold alone. Compare ticket-level and customer-level splits. Report errors per customer alongside the overall count. A large account can dominate an average.

Check the queue breakdown too. If only one customer files hardware tickets, a fold that holds it out may leave the model with no hardware examples at all. Collect more examples or report the gap explicitly.

For a service that mostly handles returning customers, add a time-based test. Train on earlier tickets and score later ones, keeping replies from the same incident together. For a new account, start with routing suggestions a person can correct. Track those corrections separately until you know how the router behaves on unfamiliar language.

[Cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) · [GroupKFold](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html) · [Avoiding data leakage](https://scikit-learn.org/stable/common_pitfalls.html)
