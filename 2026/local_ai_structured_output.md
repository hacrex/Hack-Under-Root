---
id: hur-2026-local-ai-structured-output
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- Local AI
- JSON
- Python
description: Catch an invoice that passes the JSON parser but fails a simple accounting rule. Learn what constrained generation can and cannot verify.
---

# Your local model returned valid JSON. Why is the invoice wrong?

An invoice lists two adapters at ₹450 each and a ₹50 delivery fee. Your extraction service returns ₹900 as the amount due. It found a number printed on the page. It picked the subtotal.

A JSON grammar can make the reply easy to parse. Deciding which number you owe still takes a second check.

## Make a small contract for a single invoice layout

Suppose this supplier bills in rupees, includes tax in the unit price and offers no discounts. Ask for quantity, unit price, delivery and amount due as integers in the units shown below. Tell the model to flag an unreadable invoice for review through a separate outcome.

With llama.cpp, check that the schema features you need survive conversion to a grammar. Describe the fields in the prompt too. Constraining which characters the model can produce doesn't teach it the difference between a unit price and a line total.

Try the arithmetic on the extracted object in Python.

```python
def check(row):
    fields = {"qty", "unit_paise", "delivery_paise", "due_paise"}
    if type(row) is not dict or set(row) != fields:
        return "shape"
    if any(type(v) is not int or v < 0 for v in row.values()):
        return "value"
    if row["qty"] == 0:
        return "quantity"
    total = row["qty"] * row["unit_paise"] + row["delivery_paise"]
    return "agrees" if total == row["due_paise"] else "review"

print(check(dict(qty=2, unit_paise=45000,
                 delivery_paise=5000, due_paise=90000)))
```

The result is `review`. Change the last value to 95000 and the arithmetic agrees. Keep the original page available to the reviewer. Two misread amounts can balance perfectly.

## What happens when the supplier adds a discount?

A ₹50 coupon brings the correct amount back to ₹900. Retrying until the model outputs ₹950 would quietly turn an accurate extraction into an overpayment. Route that layout for review and add a discount field only after collecting examples.

On your test set, count parse failures, arithmetic disagreements and exact matches against the printed amount separately. Only the last measurement tells you how often you picked the right number.

[llama.cpp](https://github.com/ggml-org/llama.cpp) · [Grammar support](https://github.com/ggml-org/llama.cpp/blob/master/grammars/README.md)
