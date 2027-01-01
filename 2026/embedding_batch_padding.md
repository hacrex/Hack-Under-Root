---
id: hur-2026-embedding-batch-padding
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- Local AI
- Embeddings
- Performance
description: Calculate the padding cost of mixing short and long documents in one batch. Try a length-based grouping strategy without losing document IDs.
---

# How 662 tokens took 2,040 slots in an embedding batch

A nightly indexing job has 32 documents left. Thirty-one are brief ticket titles. The last one is a two-page incident report. Which one determines how much space the input tensor takes?

With a conventional rectangular batch padded to the longest sequence, that report sets the width of every row. The attention mask tells the model which positions are padding. The tensor still has to hold them.

## Eight rows make the cost visible

Take eight hypothetical lengths after tokenisation, including special tokens. Feed them to an encoder four at a time. Keep the same batch size and change only the order.

```python
lengths = [20, 480, 24, 32, 28, 30, 22, 26]

def slots(rows, size=4):
    total = 0
    for i in range(0, len(rows), size):
        batch = rows[i:i + size]
        total += len(batch) * max(batch)
    return total

print(sum(lengths), slots(lengths), slots(sorted(lengths)))
```

There are 662 useful positions. The first arrangement allocates 2,040 slots. Sorting brings that to 2,024. That's a saving of just 16 positions. One long row is still dragging three short ones along with it.

Try a different boundary. Put the seven short titles in one batch and run the report alone.

```python
short = [n for n in lengths if n < 100]
print(slots(short, 7) + slots([480]))
```

Now you need 704 positions. The long row's original four-row batch alone took 1,920, exactly four times the space needed for the report by itself.

## Keep the title attached to its vector

For an offline job, carry the source ID through tokenisation, sorting and embedding. Write each result back by ID. A job that silently pairs the first sorted vector with the first unsorted ticket can finish early and spoil every search.

With a Transformers tokenizer, compare `padding="longest"` with your actual settings. If every batch is padded to a fixed maximum, grouping won't shrink its width. Some runtimes also remove padding internally. Measure elapsed time, peak memory and completed documents per second on a representative import before promising any speedup. The slot count alone can't predict elapsed time.

[Transformers padding and truncation](https://huggingface.co/docs/transformers/v4.57.1/en/pad_truncation)
