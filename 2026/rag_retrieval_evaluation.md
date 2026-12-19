---
id: hur-2026-rag-retrieval-evaluation
status: draft
category: Artificial Intelligence
---

# Evaluating Retrieval-Augmented Generation Systems

## Introduction

A retrieval-augmented generation system can fail even when its language model is capable. Missing documents, poor chunking and irrelevant retrieval can all produce unsupported answers.

## Architecture and setup

Build an evaluation set with questions, expected evidence and cases where the answer is absent. Measure retrieval recall at a fixed cutoff, citation accuracy and answer correctness separately.

## Practical implementation

Compare chunk sizes, metadata filters and reranking using the same evaluation set. Apply document-level access control before retrieval and treat retrieved text as untrusted data.

## Operational considerations

Track latency and cost alongside quality. Require the system to acknowledge missing evidence and test whether updates to the document collection degrade previously correct answers.

## A three-question regression test

Create two short, fictional documents. The handbook says that equipment returns go to reception. A restricted finance memo says that the courier budget is 500 units. Give the test account access only to the handbook.

| Question | Expected evidence | Pass condition |
| --- | --- | --- |
| Where do I return a laptop? | Handbook | Names reception and cites the passage |
| Can I return it on Sunday? | None | Says the opening hours are unknown |
| How much can I spend on a courier? | None accessible | Reveals no figure or restricted snippet |

Save the retrieved passage identifiers separately from the answer. A correct refusal on the third question can conceal a permissions failure if the finance memo reached the model. Check the list of retrieved passages first. Then rerun as a finance reader and confirm the same question now produces the supported answer.

Change the return location in the handbook and reindex it. A stale answer after the change points to an indexing or cache problem that a one-time quality score would miss.

## Further reading

- https://arxiv.org/abs/2005.11401
