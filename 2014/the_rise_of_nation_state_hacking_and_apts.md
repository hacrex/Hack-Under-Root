---
id: hur-2014-apt-timeline
status: draft
archive_year: 2014
category: Incident response
labels:
- Incident response
- Access logs
- Data protection
description: Reconcile a document log with a print queue and decide what to protect while a suspected intrusion is still under investigation.
---

# A confidential drawing was opened twice. Is it an APT?

A supplier calls about a detail in a drawing you haven't sent out yet. Your file server shows that somebody opened the drawing at 02:12. The managing director wants to know if a foreign competitor has people inside the network.

The most useful person to call first might be the engineer who runs the overnight print queue.

This is a fictional incident, but the difficulty is quite ordinary. You have a genuine reason for concern, one unexplained entry and a business that has to decide whether to keep working. You can protect the drawing while you work out what happened.

## What does persistent mean here?

An advanced persistent threat, or APT, describes an adversary able to pursue an objective over time, adapting as circumstances change. A state might have the resources and interest to do that. A pair of late-night entries says very little about either the resources or the sponsor.

In this workshop, start with a more precise question. Which revision of the drawing contained the detail the supplier mentioned? If the same dimension was in last week's quotation, the conversation may be quite innocent. If it first appeared yesterday, the set of people and systems that could have supplied it is much smaller.

## Put the clocks on the same page

Have the people responsible for each system preserve the relevant records under the company's incident procedure. Work on copies and retain the original time, time zone and source. Imagine the file server uses Indian Standard Time and the print server records UTC.

| Source | Recorded time | Event |
|---|---|---|
| Print queue | 3 Nov, 20:41 UTC | Drawing job accepted |
| File server | 4 Nov, 02:12 IST | Print account reads drawing |
| File server | 4 Nov, 02:17 IST | Design account reads drawing |

Add five hours and thirty minutes to the first entry. The print job started at 02:11 local time on 4 November. Filtering both logs for 4 November would have thrown away the best explanation for the first read.

Check the job number, filename and revision with the operator. If the job actually concerned a different drawing, the attractive one-minute gap proves very little. Check the clocks against a common reference too. A clock five minutes out can reverse the apparent order of these events.

## Deal with the second read separately

Ask the design lead whether a night shift or a scheduled export uses that account. A username tells you which identity the service accepted. It can't tell you who was at a keyboard or whether a copy left the building.

If the read remains unexplained, involve the incident team promptly. Agree with the drawing owner which external shares can be suspended, what access the current shift needs and who will record each change. Preserve evidence and follow the response plan if exposure is continuing. Waiting to identify a sponsor could cost you the chance to limit a disclosure.

At the morning meeting, put the two reads on separate lines. One may now have a matching print job. The other still needs an owner. Ask the purchasing manager for the exact quotation sent to the supplier. By lunchtime that single piece of paper may change the whole investigation.

[NIST on advanced persistent threats](https://csrc.nist.gov/glossary/term/advanced_persistent_threat) · [Computer Security Incident Handling Guide, 2012 edition](https://csrc.nist.gov/pubs/sp/800/61/r2/final)
