---
id: hur-2025-deepseek-forecasts
status: draft
category: AI & Emerging Tech
legacy_archive_label: August 2025
archive_year: 2025
description: Test a promotion flag against last week's demand. Count short shifts and excess capacity alongside the average forecast error.
labels:
- DeepSeek
- Forecasting
- Operations
---

# Can DeepSeek help cut warehouse overtime even if forecast error rises?

The warehouse closes tomorrow's shift roster at 4 pm. At 4:10 a promotion arrives in the sales inbox. Should a forecast produced at four have known about it?

That ten-minute gap is where I'd start a DeepSeek experiment. A model that reads sales notices can save a planner a lot of typing. A test that hands it the final version of every notice can give it a remarkable ability to predict yesterday.

## Give the model the inbox as it stood at four

Keep each version of an announcement with the time it reached the planning team. For a dry run, use these invented messages about the same product.

```text
15:20  M17  Tea, 500 g. Friday only. Two packs for ₹180.
16:10  M18  Correction to M17. Offer moves to Saturday.
```

Ask DeepSeek to extract the product, pack size, offer day and source ID. Supply only the first record for Thursday's 4 pm cutoff. A reviewer should find a Friday promotion tied to M17. For Friday's planning run both records are available, and the correction matters.

Keep the original forecast when a correction arrives. You can always issue a revised staffing plan, but you need both versions to tell whether better extraction or a later cutoff saved the shift.

## The error the packing team feels

Use last week's count for the same weekday as a baseline. Compare it with a second estimate that adds a fixed uplift on promotion days. Here's a small Python example. The uplift is a trial assumption, and the numbers are fictional.

```python
actual = [100, 100, 100, 200]
base = [80, 80, 80, 180]
promo = [True, True, True, False]
adjusted = [n + 50 * flag for n, flag in zip(base, promo)]

for plan in (base, adjusted):
    gap = [a - p for a, p in zip(actual, plan)]
    print(sum(map(abs, gap)) / len(gap),
          sum(max(g, 0) for g in gap),
          sum(max(-g, 0) for g in gap))
```

The baseline misses by 20 orders a day on average and leaves 80 orders uncovered. The adjusted plan misses by **27.5** on average, yet leaves just 20 uncovered. It also buys capacity for 90 orders nobody places.

Suppose an uncovered order costs ₹30 in overtime and a spare slot costs ₹10. The baseline costs ₹2,400. The adjusted plan costs ₹1,500. If spare slots cost ₹25 each, that second figure jumps to ₹2,850. Same predictions, different staffing decision.

## Find the failure you can fix

Repeat the comparison across several weeks, fitting the uplift only on earlier days. Run it again with a human reading the same notices. If both versions miss Saturday, inspect the timing and the uplift. If only the automated version misses it, inspect how the model linked the correction to M17.

Before paying for another model, check how many shift changes a 4:15 cutoff would have caught.

[DeepSeek-R1 model documentation](https://github.com/deepseek-ai/DeepSeek-R1) · [Rolling forecast evaluation](https://otexts.com/fpp3/tscv.html)
