---
id: hur-2024-gpt-percentage-points
status: draft
archive_year: 2024
category: Writing
labels:
- Writing
- AI
- Analytics
description: Use a two-week shop report to catch three different claims hiding behind a change in conversion rate.
---

# A GPT headline says sales rose 50%. Check the denominator first

“Sales jump 50%” is a tempting headline for a small shop. The owner opens the till report and finds twelve orders in both weeks. Nobody has lost a transaction. The generated headline attached a perfectly reasonable calculation to the wrong noun.

## Give the editor the counts

Here's the whole fictional report. The shop counts at most one completed order per visit.

```text
                visits    orders    conversion
Week one           600        12          2%
Week two           400        12          3%
```

Conversion increased by **one percentage point**. Relative to the original 2%, the increase is 50%. Completed orders stayed flat. Revenue could have moved in either direction because we don't know the order values.

Read the story backwards from the headline. A claim about orders needs the orders column. A claim about conversion needs both columns. A claim about money needs another source entirely.

## Give the assistant a harder editing job

Ask for a heading that includes order volume and the change in traffic. Then ask it to list the two source cells behind each number it uses. A concise version might read “Shop keeps 12 orders as visits fall by a third.” That sentence gives the owner something concrete to investigate.

Now change week two to 600 visits and 18 orders. The conversion rates are identical to the first example. This time order volume really did rise by 50%. A prompt containing only the percentages can't tell the two stories apart.

Before attributing the gain to a redesigned checkout, check traffic sources and tracking coverage. Losing a group of casual visitors can lift conversion without improving a single customer's checkout experience. With twelve orders, even one late transaction can move the result considerably.

Save the counts beside the copy. When a number changes before publication, the next editor can rebuild the sentence in seconds.

[Eurostat guide to percentage points](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Glossary%3APercentage_point)
