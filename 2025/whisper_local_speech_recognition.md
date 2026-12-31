---
id: hur-2025-whisper-local-speech-recognition
status: draft
category: Artificial Intelligence
archive_year: 2025
labels:
- Local AI
- Whisper
- Audio Processing
description: Run whisper.cpp on a local recording and separate a fixed subtitle offset from a growing timing error before editing every caption.
---

# Whisper got the words right. Why do the subtitles drift by the end?

The opening caption is a second late. By the closing remarks it's nearly eight seconds behind. Dragging the whole subtitle track left fixes the introduction and leaves the last speaker talking over the previous sentence.

Before transcribing the recording again, check whether the transcript and the video came from the same edit.

## Give yourself three landmarks

Use an authorised recording and note three phrases you can identify precisely near the beginning, middle and end. On a local machine with FFmpeg, a compatible whisper.cpp build and a downloaded multilingual model, prepare a short practice recording. These commands assume the executable is on your path.

```bash
ffmpeg -i meeting.mp4 -vn -ar 16000 -ac 1 -c:a pcm_s16le meeting.wav
whisper-cli -m models/ggml-base.bin -f meeting.wav -osrt -of meeting
```

Choose a fresh output directory. If the file contains several audio tracks, identify the right one and select it explicitly when extracting. Listen to the WAV before launching a long transcription. The wrong language track or a commentary track can sound like a model failure.

## Plot the error with three numbers

Suppose the captions are two seconds late at minutes one, ten and twenty. A fixed offset is a reasonable first correction. Check whether the final video acquired a title sequence or lost some leading silence.

Now suppose the delays are one, four and seven seconds. A single shift can't align those points. Compare the duration and playback rate of the source audio with the final cut. A jump from one second to seven at a single edit suggests missing material. A gradual change makes a clock or speed difference worth investigating.

If most phrases align and only a few start early, review segment boundaries and pauses. Larger models can improve the words without repairing an edit made after transcription.

Open the subtitles against the final video and check names, numbers and speaker changes at normal playback speed. Keep the extracted audio and subtitle file under the same access restrictions as the original. A searchable transcript can expose a private remark far more easily than a long recording.

[whisper.cpp](https://github.com/ggml-org/whisper.cpp)
