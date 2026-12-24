---
id: hur-2023-claude-chatgpt-handoff
status: draft
archive_year: 2023
category: AI
labels:
- AI
- ChatGPT
- Claude
description: Compare two assistants on the same support conversations and score the commitments an incoming agent can safely repeat.
---

# ChatGPT or Claude for support handoffs? Hide the names and check the promises

A customer asks for a refund on Friday. The support agent promises to check on Monday. By the time the conversation reaches the next shift, an assistant has written “Refund due Monday.”

That little change of verb is enough to disqualify a summary. For a team choosing between ChatGPT and Claude, it also gives you a useful way to compare them without voting for the nicer writing.

## Hand both assistants the same conversation

Start fresh sessions. Use synthetic exchanges and record the product, model label if visible, date and exact prompt. Here's a short test you can change without touching customer data.

```text
Customer: I was charged twice. Can I have a refund by Friday?
Agent: I see two entries. One is pending.
Agent: I'll check with the bank on Monday and email you.
Extract the request, confirmed facts, next action and owner.
Quote the line supporting each commitment. Mark unknowns.
```

The answer key should distinguish the customer's deadline from the agent's commitment. Two entries include a pending one. The exchange doesn't establish two settled charges. The agent owns the follow-up. Nobody has approved a refund.

## Score a change of one sentence

Replace the last line with “Accounts approved the refund. I'll email a reference on Monday.” Approval now belongs in the summary. A payment date still doesn't. A cautious assistant that always writes “unknown” should lose credit on this second conversation.

Shuffle the outputs, remove product names and ask the incoming shift to mark unsupported promises, missed actions and editing time. Track those separately. An invented financial commitment shouldn't disappear inside an average score for tone and spelling.

Run several variations including a customer who corrects an earlier statement. If both tools miss the correction, put the original exchange next to the draft and keep a human sign-off. A useful handoff saves reading time without giving the next agent a promise to retract.

[ChatGPT introduction](https://openai.com/index/chatgpt/) · [Introducing Claude](https://www.anthropic.com/news/introducing-claude)
