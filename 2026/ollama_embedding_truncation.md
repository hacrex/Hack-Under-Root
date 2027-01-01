---
id: hur-2026-ollama-embedding-truncation
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- Ollama
- Embeddings
- Document search
description: Use the truncate option on Ollama's embed endpoint to catch oversized passages before they reach your search index.
---

# Ollama returned an embedding. Did it read the last page?

The first page of a travel policy is easy to find. The last page contains a single exception for night shifts. Search for that exception and you get three paragraphs about ordinary travel.

Take one failed document out of the search system. Can the embedding model accept the passage you actually sent it?

Ollama's `/api/embed` endpoint defaults to truncating inputs that exceed the context window. A successful response can give you a vector for a shortened input. Your database can still display the full passage beside that vector. Reading the displayed text won't expose the discrepancy.

## Make oversized inputs fail visibly

Use a local instance with an embedding model already installed. This example uses `embeddinggemma`. Start with harmless, short text and set `truncate` explicitly.

```bash
curl -sS -w '\nHTTP %{http_code}\n' \
  http://localhost:11434/api/embed \
  -H 'Content-Type: application/json' \
  -d '{"model":"embeddinggemma","input":"Night shift travel","truncate":false}'
```

A successful response includes an `embeddings` array. Repeat with a synthetic passage longer than the active context, using the same model and settings. Here is one way to send a longer test using Python and curl on a development machine.

```bash
python3 -c '
import json
body = "Day shift. " * 6000 + "Night shift exception."
print(json.dumps(dict(model="embeddinggemma", input=body, truncate=False)))
' | curl -sS -w '\nHTTP %{http_code}\n' \
  http://localhost:11434/api/embed \
  -H 'Content-Type: application/json' --data-binary @-
```

The repetition count is a convenient test input. The tokenizer and active context determine whether it fits. Expect an error for the oversized input. Read the message before blaming length. A missing model also makes the request fail.

## A page break isn't a token budget

Imagine a 2,400-token passage and a limit of 2,048 input tokens. At least 352 positions won't fit. Moving the exception to the first line might rescue this one search and quietly displace a different rule.

Instead, split at the section heading. Keep the night-shift exception with the sentence identifying who qualifies. Count any title or instruction prefix you prepend to each section. Submit both parts with truncation disabled and keep their source positions.

In a test collection, retire the old vector and query for an ordinary trip and a night-shift trip. Check which section IDs appear before the language model sees anything.

If the original full passage already passes the strict request, look at the extracted text next. A scanned page that never made it through OCR can't be recovered by increasing the context window.

[Ollama embed API](https://docs.ollama.com/api/embed) · [Embedding models](https://docs.ollama.com/capabilities/embeddings)
