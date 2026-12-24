---
id: hur-2022-monday-demand-forecast
status: draft
archive_year: 2022
category: Predictive analytics
labels:
- Predictive analytics
- Python
- Forecasting
description: Compare two forecasts for a weekly order cycle. Run a small chronological test and see how a holiday changes the result.
---

# Can a demand forecast beat last Monday's order count?

The produce warehouse needs tomorrow's carton count before the packing team goes home. Somebody suggests a machine learning model. Give it a rival that takes ten seconds to explain. Predict the same number of cartons as the corresponding weekday last week.

That simple forecast can be surprisingly hard to beat when the dispatch schedule drives demand.

## Keep tomorrow out of the training data

Imagine these daily order counts for two weeks, starting on a Monday. The shop opens for a shorter shift on Saturday and closes on Sunday. Use Python 3 to compare two one-day-ahead forecasts.

```python
orders = [90, 54, 52, 50, 62, 21, 0,
          94, 56, 50, 51, 60, 22, 0]
for lag in (1, 7):
    errors = [abs(orders[i] - orders[i-lag])
              for i in range(7, 14)]
    print(lag, errors, round(sum(errors) / 7, 2))
```

The one-day rule takes Sunday's zero into Monday and misses by 94 cartons. The weekly rule predicts 90 and misses by four. Over the second week, the weekly errors add up to 12 cartons, giving a mean absolute error of about 1.71 per day.

Both rules get to see the previous day's actual count before making the next prediction. If your supplier needs a full week on Friday, that first rule is quietly using information you'll never have at order time. Rerun the comparison with a fixed cutoff.

## Turn Monday into a holiday

Replace 94 with zero. The weekly forecast now sends 90 cartons to a closed shop. A calendar available when you make the forecast could have prevented the mistake. A note entered after the holiday would make the test look better without helping the warehouse.

Track shortages and excess cartons separately if they have different costs. Run several months of weekly cutoffs before picking a winner. Two weeks are enough to find a flaw in a test and far too little to budget a year of packaging.

[Seasonal naïve forecasts](https://otexts.com/fpp3/simple-methods.html) · [Time series cross-validation](https://otexts.com/fpp3/tscv.html)
