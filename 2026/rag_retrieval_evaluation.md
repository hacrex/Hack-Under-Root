# Evaluating Retrieval-Augmented Generation Systems

**Date:** 2026 (archive year; exact publication date not assigned)
**Category:** Artificial Intelligence
**Status:** Draft — newly written archive contribution

---

## Introduction

A retrieval-augmented generation system can fail even when its language model is capable. Missing documents, poor chunking and irrelevant retrieval can all produce unsupported answers.

## Architecture and setup

Build an evaluation set with questions, expected evidence and cases where the answer is absent. Measure retrieval recall at a fixed cutoff, citation accuracy and answer correctness separately.

## Practical implementation

Compare chunk sizes, metadata filters and reranking using the same evaluation set. Apply document-level access control before retrieval and treat retrieved text as untrusted data.

## Operational considerations

Track latency and cost alongside quality. Require the system to acknowledge missing evidence and test whether updates to the document collection degrade previously correct answers.

## Further reading

- https://arxiv.org/abs/2005.11401
