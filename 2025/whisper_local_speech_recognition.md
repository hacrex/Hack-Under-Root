---
id: hur-2025-whisper-local-speech-recognition
status: draft
category: Artificial Intelligence
---

# Offline Speech Recognition with Whisper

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
