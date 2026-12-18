# Offline Speech Recognition with Whisper

**Date:** 2025 (archive year; exact publication date not assigned)
**Category:** Artificial Intelligence
**Status:** Draft — newly written archive contribution

---

## Introduction

Local speech recognition can transcribe recordings without uploading audio to a remote transcription API. Whisper and compatible implementations support several model sizes and languages.

## Getting started

Install a supported implementation such as whisper.cpp and obtain an appropriate model. Convert audio to the input format expected by the selected tool and test short recordings before processing large files.

## Practical implementation

Compare word accuracy and processing time across model sizes. Background noise, accents and overlapping speech can degrade results. Review timestamps and technical terminology manually.

## Operational considerations

Obtain permission to process recordings and protect transcripts as sensitive data. Local execution does not remove the need for retention policies.

## Further reading

- https://github.com/ggml-org/whisper.cpp
