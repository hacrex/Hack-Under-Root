---
id: hur-2023-deepseek-forecast-review
status: draft
archive_year: 2023
category: AI
labels:
- AI
- DeepSeek Coder
- Python
description: Change tomorrow's data and see whether yesterday's prediction moves. Catch a subtle Python indexing error in generated forecasting code.
---

# A one-line test for a forecast function written with DeepSeek Coder

A stock forecast for Monday changes after you enter Friday's sales. Unless somebody corrected the earlier records, your function has found a way to read the future.

DeepSeek Coder can help write the Python around a forecasting experiment. The most useful instruction you can give a coding assistant here is a constraint on what data the function is allowed to see.

## Make the future conspicuous

Suppose a shop uses the previous day's sales as a baseline. Here's a deliberately faulty implementation for review. It's a constructed example, independent of any particular model run.

```python
def previous(values):
    return [values[i - 1] for i in range(len(values))]

print(previous([12, 14, 11, 15, 10]))
print(previous([12, 14, 11, 15, 900]))
```

The first prediction jumps from 10 to 900. For the first row, `i - 1` is negative one. Python treats that as the final item in the list. The function produces an answer for every day and never raises an exception.

On Friday the forecast should still be Thursday's 15. The surprising part is Monday, when the shop had no earlier observation in this series.

## Make “unknown” an acceptable answer

```python
def lag_one(values):
    return [None, *values[:-1]] if values else []

a = [12, 14, 11, 15, 10]
assert lag_one(a) == [None, 12, 14, 11, 15]
assert lag_one(a) == lag_one(a[:-1] + [900])
assert lag_one([]) == []
```

Exclude the missing first prediction from scoring and report how many rows remain. Filling it with zero gives the model a made-up starting point.

Apply the same idea to a more elaborate pipeline. Change a future value and check every earlier prediction. If they move even with correct indexing, inspect steps such as fitting a scaler on the complete series. A clean loop can't undo information already mixed into its inputs.

[DeepSeek Coder project](https://github.com/deepseek-ai/DeepSeek-Coder) · [Python sequence operations](https://docs.python.org/3.11/library/stdtypes.html)
