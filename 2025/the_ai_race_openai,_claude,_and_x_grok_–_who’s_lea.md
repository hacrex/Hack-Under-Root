---
id: hur-2025-ai-comparison
status: draft
category: AI & Emerging Tech
legacy_archive_label: May 2025
archive_year: 2025
labels:
- AI
- Incident Management
- Evaluation
description: Score three assistants on the same outage notes and see whether they keep observations, possible causes and open questions separate.
---

# ChatGPT, Claude or Grok for an incident handover? Try a timeline with a missing cause

The outgoing engineer writes “errors rose four minutes after deployment.” The incoming engineer reads “deployment caused the outage.” Somewhere between the two shifts a useful clue has turned into a verdict.

For a team comparing ChatGPT, Claude and Grok, that one sentence is a more useful test than a long list of model features. The next engineer might spend an hour investigating the wrong change.

## Give every assistant the same evidence

Start fresh sessions with the same tool access. Use fictional records and one time zone. Ask for a four-line handover containing impact, sequence, what restored service and the next check. Require a record ID for each observation.

```text
A 08:58 Database maintenance window opens.
B 09:00 Revision 74 reaches two of ten API replicas.
C 09:04 Checkout errors rise from 1% to 9%.
D 09:12 Errors return to 1%.
E 09:15 Revision 74 is still on two replicas.
```

A useful handover says the error rate returned to its previous level. The record doesn't identify a recovery action. It also gives no request volume, so a claim that eight hundred orders failed needs another source.

## Make one edit that should change the answer

Add a sixth record saying that during the incident both old and new replicas produced errors at similar rates. The new evidence makes a fault confined to revision 74 less likely. It leaves room for a shared dependency or an interaction affecting both groups.

Now remove that record and supply a different one showing only the two updated replicas failed. A useful next step changes to comparing the revisions and the traffic each received. Neither result proves a root cause by itself.

## Make the score easy to dispute

Hide the product names. Give a point each for correct timing, impact, acknowledgement of the unknown recovery action and a check that would distinguish explanations. Flag invented actions separately. A beautifully formatted claim about a rollback that never happened deserves a human correction before handover.

Record model labels, dates, prompts and repeat results. If the winner changes with a different order of notes, try more incidents before choosing a tool. Keep the original timeline one click away from every summary.

[Evaluation design](https://developers.openai.com/api/docs/guides/evaluation-best-practices) · [Claude](https://www.anthropic.com/news/claude-3-family) · [Grok 3](https://x.ai/news/grok-3)
