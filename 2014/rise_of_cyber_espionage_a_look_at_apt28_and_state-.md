---
id: hur-2014-apt28-report
status: draft
archive_year: 2014
category: Cyber espionage
labels:
- Cyber espionage
- APT28
- Attribution
description: Read FireEye's APT28 findings through the choices behind them. Work through a clock example and distinguish a likely sponsor from a local incident.
---

# How much can a working day tell us about APT28?

An office closes for the evening in Moscow. A programmer in another city finishes a build at exactly the same time. If all you have is a time recorded inside a file, which office made it?

That little problem is worth keeping in mind while reading FireEye's October report on APT28. The researchers argue that a Russian government sponsor best explains the activity they studied. Their case gets more interesting when you put the choice of targets beside the language and timing of the software.

## Start with the customers for the information

Consider the difference between the plans for a new gearbox and a confidential briefing on a country's position before a negotiation. Both could be worth stealing. The people willing to pay for them may have very different jobs.

FireEye describes sustained interest in organisations including Georgian government bodies and European security institutions. The researchers consider the collection useful for political and military intelligence. They contrast it with the widespread theft of commercial intellectual property they see in other investigations.

That tells you why they consider a government sponsor plausible. It still leaves several possible customers for the same briefing. Even a very good description of the victim won't give you the name on a purchase order.

## Read the clock twice

A compiler turns a programmer's source into a program. Some build tools put a time in the resulting file. Across a set of related files, FireEye reports patterns in compilation times consistent with a working week and office hours in the region. It also describes Russian-language clues.

Try an imaginary set of three build times. All three entries below refer to the same day in November. The offsets are examples.

| Time in UTC | Office at UTC+3 | Office at UTC+4 |
|---|---|---|
| 06:30 | 09:30 | 10:30 |
| 10:00 | 13:00 | 14:00 |
| 13:45 | 16:45 | 17:45 |

Both offices could claim a perfectly ordinary day. If you collect a few hundred samples you may see a lunch break or a weekend pattern more clearly. You may also have collected a few hundred readings from the same automated build machine. Those are quite different reasons for a tidy chart.

Ask another question about the data. Did the analyst count distinct builds or every copy received? Fifty identical copies sent to fifty recipients tell you something about distribution. They add just one observation about when the software was built.

## Which parts of the argument travel together?

The language setting and working hours could both come from one development office. Treating them as independent votes gives that office rather a lot of influence. The subjects chosen for collection tell you about another decision, potentially made by someone who never sat at a programmer's desk.

That's the distinction I'd keep in a briefing. Attribute the sponsorship assessment to FireEye, explain the observations behind it and say what remains uncertain. If your organisation works in one of the sectors mentioned, the report gives you a reason to review who can read sensitive material. A mention of your line of business gives you no evidence that anyone has read yours.

[FireEye's 27 October announcement](https://cloud.google.com/blog/topics/threat-intelligence/apt28-a-window-into-russias-cyber-espionage-operations/) · [SC Media on the timing evidence](https://www.scworld.com/news/fireeye-identifies-cyber-espionage-group-possibly-tied-to-russian-government)
