---
id: hur-2026-ollama-ndjson-stream-reader
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- Ollama
- Python
- Streaming
description: Read Ollama's newline-delimited JSON safely, catch errors after HTTP 200 and test a broken connection with a six-line fixture.
---

# An Ollama answer stops halfway. Did the model finish or did the stream break?

“The backup completed” looks reassuring. The missing words could be “with three unreadable files”. A chat client that saves everything it has received when the socket closes can turn a dropped connection into a confident answer.

For Ollama's streaming `/api/generate` endpoint, wait for the final `done` record. Keep the text provisional until then.

## Read a record at a time

A network read might end halfway through a character or contain several JSON objects. Ollama separates these objects with newlines. In Python, iterate over a binary file-like HTTP response that yields complete lines. If your client library hands you arbitrary byte chunks, buffer them until you reach a newline.

```python
import json

def fragments(lines):
    for line in lines:
        if not line.strip():
            continue
        event = json.loads(line)
        if "error" in event:
            raise RuntimeError(event["error"])
        if event.get("response"):
            yield event["response"]
        if event.get("done") is True:
            return
    raise EOFError("Missing final Ollama record")
```

Notice the order. Text on the final record still belongs to the answer. An error record stops the read even if the original HTTP status was 200. Once streaming starts, the server has already sent the status line.

## Pull the plug without running a model

Append this test to the same file.

```python
from io import BytesIO
first = b'{"response":"The backup completed","done":false}\n'
last = b'{"response":" with warnings.","done":true}\n'
print("".join(fragments(BytesIO(first + last))))
try:
    list(fragments(BytesIO(first)))
except EOFError as exc:
    print(exc)
```

The complete input prints “The backup completed with warnings.” The shortened one reports a missing final record. Try cutting the first line inside the JSON string instead. Now parsing fails before the reader can check for the last record.

In a live client, check the initial HTTP status, set a timeout and handle transport and decoding errors too. Let the reader see the partial text with an interrupted label. Keep it out of the next chat turn until they choose what to do with it.

This example reads `response` from the generate endpoint. A chat stream carries the assistant's text under `message.content`. An empty bubble with a perfectly good completion record is a reason to check which endpoint you called.

[Ollama streaming](https://docs.ollama.com/api/streaming) · [Stream errors](https://docs.ollama.com/api/errors) · [Generate](https://docs.ollama.com/api/generate) · [Chat](https://docs.ollama.com/api/chat) · [Python JSON](https://docs.python.org/3/library/json.html)
