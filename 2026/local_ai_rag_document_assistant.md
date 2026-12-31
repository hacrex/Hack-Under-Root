---
id: hur-2026-local-ai-rag-document-assistant
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- Local AI
- Qdrant
- Document search
description: Trace a PDF from extraction to a cited answer, then revoke access and check which passages a local assistant can still see.
---

# Who can read the answer from your local PDF assistant?

A team lead opens the travel policy in a local chat window and asks about hotel expenses. The answer quotes the executive allowance. The figure is real. The lead should never have seen the appendix it came from.

Start the investigation with the passage IDs sent to the model. A prompt asking it to respect permissions comes too late.

## Give the appendix a separate identity

Make a test PDF with a general limit of 3,000 rupees on page two and a restricted limit of 6,000 on page three. Extract the text page by page. If a page is a scan, inspect the OCR result against the original, especially the zeros.

Split on permission boundaries before adding any overlap between chunks. Otherwise the tail of a public chunk can contain the opening lines of the private appendix. Keep a document ID, revision, page number and audience alongside each embedding.

For a simple collection in Qdrant, a public staff search could include this example filter. The application derives the audience from the authenticated session.

```json
{
  "must": [
    {"key": "audience", "match": {"value": "staff"}}
  ]
}
```

Apply it inside the search. If the nearest three hits all come from the appendix, fetching three and discarding restricted results afterwards leaves you with an empty answer even when page two ranks fourth.

## Take access away while the chat stays open

Run a second test with a reader allowed to see both pages. Revoke appendix access, then ask the question again in the same conversation. Check the retrieved IDs, the history replayed to the model and any cached answer. A clean search can still feed a stale conversation.

Recheck permissions when opening a citation. If access changes take time to reach the index, withhold affected results until the change is confirmed. A useful staff answer gives 3,000, links to page two and opens a copy the reader can actually view without exposing page three.

[Qdrant](https://qdrant.tech/documentation/) · [Filtered retrieval](https://qdrant.tech/documentation/concepts/filtering/)
