---
id: hur-2026-local-chat-template-tokens
status: draft
category: Artificial Intelligence
archive_year: 2026
labels:
- Local AI
- Transformers
- Chat templates
description: Inspect the exact tokens your chat app sends before changing the model. Catch duplicate role markers and a missing assistant turn.
---

# Why your local chat model starts writing both sides of the conversation

You ask a local model to summarise a support ticket. It writes a decent summary, invents another question from the customer and answers that too. Before tuning temperature, find out who wrote the first word of the next turn.

A chat window shows separate bubbles. A typical instruction model receives one sequence of token IDs. The chat template turns the roles, messages and boundaries into the sequence the model learned to continue. Two applications can use the same weights and still send quite different conversations.

## Look at the last line of the prompt

Try this with Transformers 4.57.1, Jinja2 3.1 or newer and a trusted local chat tokenizer that ships with a template. A GPU and the model weights can sit this one out.

```python
from transformers import AutoTokenizer

tok = AutoTokenizer.from_pretrained(
    "./chat-tokenizer", local_files_only=True
)
turns = [{"role": "user", "content": "Summarise ticket 42."}]
for start in (False, True):
    args = dict(add_generation_prompt=start)
    text = tok.apply_chat_template(turns, tokenize=False, **args)
    ids = tok.apply_chat_template(turns, tokenize=True, **args)
    print(start, repr(text[-100:]), len(ids))
    assert ids == tok(text, add_special_tokens=False).input_ids
```

A small test tokenizer with an explicit speaker label produced four IDs without the cue and five with it. Its last line changed from `Summarise ticket 42.` to `assistant`. Those counts belong to the test vocabulary. Your checkpoint will have its own.

The printed representation makes trailing line breaks visible. On a template with an explicit assistant header, the second version should end with the cue to start answering. Some templates use the same ending in both cases. Check the template supplied with your checkpoint before adding anything by hand.

The assertion compares two ways of creating the input. When you render text first, a second tokenisation pass can add another beginning-of-sequence marker. Count the IDs at the start as well as the end. A duplicated marker can be invisible in the chat window.

## Where does your server take over?

If the endpoint accepts role and content pairs and applies its own template, send those pairs directly. Wrapping an already formatted transcript inside one user message can give the model two sets of speakers.

Now try the ticket again. If the first reply begins correctly but continues into a second speaker, inspect the server's end-of-turn token settings and the actual finish reason. A reply cut off at a fixed token limit tells you very little about whether the server recognised the natural end of the answer.

[Transformers 4.57.1 chat templates](https://huggingface.co/docs/transformers/v4.57.1/en/chat_templating)
