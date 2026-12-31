---
id: hur-2025-local-embeddings-semantic-search
status: draft
category: Artificial Intelligence
archive_year: 2025
labels:
- Local AI
- Embeddings
- Search
description: Diagnose a search result that finds an expired policy. Separate document eligibility from vector similarity and know when to rebuild the index.
---

# Why local semantic search returns the right handbook and the wrong policy

Search for “How much can I claim for a late taxi?” and the first result says ₹600. The current handbook says ₹900. The search engine has found an almost perfect match in last year's handbook.

I'd keep that result around while debugging. It tells you the model understands the question rather well. The missing information is which edition the reader is entitled to use.

## Build a collection with a trap

Start with three fictional documents. The first allows ₹600 until 31 March. The second allows ₹900 from 1 April. The third covers hotel bills. Give each passage a stable document ID, section, effective interval and access group before generating embeddings locally.

Keep the heading with the paragraph that states the amount. A chunk containing only “up to ₹900 with a receipt” could describe almost any expense. Preserve a link back to the source so the reader can check the conditions.

Use the same compatible embedding model and revision for both sides. When a model specifies different prompts for queries and passages, follow those instructions. Equal vector dimensions alone tell you nothing about compatibility.

## Ask the same question twice

First ask about a journey on 30 March. Then change only the journey date to 2 April. For this exercise the travel date determines eligibility. A query run in May must still find the older policy for March travel.

Apply the reader's permissions and the effective interval when selecting eligible candidates. Rank the surviving passages by similarity. If you fetch only one result and discard it afterwards, the expired page can crowd out a perfectly valid answer.

Record the top three passage IDs for each question. If the correct paragraph never appears, inspect the extracted text and chunk boundary. If it appears first and a downstream assistant still quotes ₹600, inspect which passages reached the answer step.

## Keep one old question for the next upgrade

When changing models, build a parallel index and re-embed the documents. Test both dates and an account without permission. Switch over only when the new index returns the intended edition and respects the access boundary. A faster wrong answer is still an expensive taxi ride.

[Sentence Transformers](https://www.sbert.net/) · [Semantic search examples](https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html)
