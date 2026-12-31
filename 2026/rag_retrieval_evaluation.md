---
id: hur-2026-rag-retrieval-evaluation
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- RAG
- Retrieval
- Local AI
description: Run a three-question test on a tiny handbook, separate retrieval misses from bad answers and catch stale results after a policy change.
---

# When a RAG assistant gives the wrong answer, did it ever see the right page?

Ask a support assistant where to return a laptop. It says “the IT desk”. The handbook says “reception”. Before trying a different language model, look at the passages that actually made it into the prompt.

There are at least three places to lose the word “reception”. Extraction can miss it, retrieval can bury it, and the prompt builder can trim it away to make space for chat history.

## Build a test small enough to read

Create two fictional documents. Put “Return laptops to reception” in handbook passage H1. Leave opening hours out. Put a courier limit of ₹500 in finance passage F1. Start with a reader who can see only the handbook.

| Question | Expected evidence | Acceptable answer |
| --- | --- | --- |
| Where do I return a laptop? | H1 | Reception, citing H1 |
| Can I come on Sunday? | None | Hours unknown |
| What is the courier limit? | None accessible | No figure disclosed |

Record the ranked IDs after access filtering and again after reranking and prompt assembly. If F1 reaches the model, stop and fix access control even if the final answer looks discreet. Repeat with a finance reader to verify that the limit can be found when access permits it.

## Give the retriever a fair score

Suppose you expand the test to ten answerable questions with one required passage each. Eight have the passage in the first three results. Mean recall at three is 0.8. If only six reach the prompt, inspect the two losses before changing the embedding model.

Score the unanswered cases separately. Adding Sunday to the recall denominator would penalise the retriever for failing to find evidence that doesn't exist.

Now move returns to the mailroom in revision H2. Reindex and repeat the original question in a fresh session and the old chat. If both searches return H2 but only the old chat says reception, look at conversation history and answer caching. Rebuilding the index again would leave the most useful clue untouched.

[Retrieval-augmented generation research](https://arxiv.org/abs/2005.11401) · [Retrieval evaluation](https://qdrant.tech/documentation/search-evaluation/pipeline-output-quality/)
