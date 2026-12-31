---
id: hur-2025-hugging-face-community
status: draft
category: AI & Emerging Tech
legacy_archive_label: February 2025
archive_year: 2025
description: Compare meeting transcripts with a ten-word test, a local place-name list and a stopwatch for volunteer corrections.
labels:
- Hugging Face
- Speech Recognition
- Local AI
---

# Which Hugging Face speech model gets the meeting decision right?

A volunteer searches the minutes for “Khamgaon” and gets no results. The meeting spent half an hour on the town's water supply. The recording is fine. The transcription software chose a different spelling every time someone said the name.

For a public meeting archive, I'd put that search failure on the first page of the model comparison. It tells you something a single transcription score can't.

## Try a ten-word vote

Use this fictional reference sentence. Count words separated by spaces and ignore punctuation.

> The council did not approve the Khamgaon water project today.

Suppose one model drops “not”. A second drops “today”. Both outputs have one deletion among ten reference words. Each has a word error rate of 10%. One reverses the decision. The other loses a time reference that the meeting date may help recover.

Word error rate adds substitutions, deletions and insertions, then divides by the reference word count. Keep it for comparing general transcription effort. For a meeting, keep another small set of checks for decisions, locations, dates and amounts.

## Build a listening test from the room

With permission, select short clips from a lectern microphone, a distant seat and a discussion where speakers switch between Marathi and English. Keep clips from the same recording together. A quiet rehearsal can help you choose settings, but reserve a different meeting for the final test.

Have two fluent listeners prepare the reference. Agree in advance how to handle names in different scripts. A search for “खामगाव” might need to find a correctly transcribed “Khamgaon”. If the words are right and search still fails, try a reviewed list of aliases in the index. Replacing the speech model won't fix a search box that knows only one spelling.

For each candidate on Hugging Face, record its repository, exact revision, licence, language coverage and evaluation conditions. The [model card guide](https://huggingface.co/docs/hub/model-cards) explains where authors can document those details. Check that you can process the recordings under your group's agreement. A model download and a hosted transcription service involve different data flows.

## Put a volunteer on the clock

Imagine one model transcribes an hour in six minutes but needs 28 minutes of corrections. Another takes twelve minutes and needs eight minutes of corrections. In a sequential workflow the second finishes in twenty minutes, fourteen minutes sooner. If the computer runs overnight, the volunteer saves twenty minutes of hands-on work.

Give the editor a timestamped link to the audio for every disputed vote. Leave an uncertain name marked for review. Try a place-name search on the finished index and listen to the matching passage. That's the trip a resident will actually make.

[Hugging Face audio course on transcription metrics](https://huggingface.co/learn/audio-course/chapter5/evaluation)
