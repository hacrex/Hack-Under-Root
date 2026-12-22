---
id: hur-2019-after-hours-logins
status: draft
archive_year: 2019
category: Security monitoring
labels:
- Security monitoring
- Log analysis
- Time zones
description: Normalise two authentication records before counting unusual logins. Separate event time from delivery time and check whether a second session really exists.
---

# Investigating after-hours logins when the clocks disagree

The overnight report shows a finance login at 03:42. The employee remembers signing in at 09:12. Both times are quite precise. Ask which timezone the report uses before asking the employee about an overnight login.

A useful first investigation has a narrow question. Did this account start an interactive session outside its agreed working hours?

## Put the events on the same clock

Here are two invented records from an identity service and an application. The shared request ID is `r17`. Each system prints a numeric UTC offset.

```python
from datetime import datetime, timezone
events = [
    ("identity", "2019-10-08 03:42:00 +0000"),
    ("finance",  "2019-10-08 09:12:02 +0530"),
]
for name, stamp in events:
    t = datetime.strptime(stamp, "%Y-%m-%d %H:%M:%S %z")
    print(name, t.astimezone(timezone.utc))
```

Python 3 puts the events at 03:42:00 and 03:42:02 UTC. On an India office clock that first event happened at 09:12. The two seconds fit a sign-in followed by an application request. Check that the request ID actually travels between the services. Identical short numbers generated independently are weak evidence.

If a collector recorded both messages at 11:00, check when its forwarding queue drained. Searching by arrival time could move an entire morning of logins into the wrong hour.

## Give the hypothesis a chance to survive

Change the application timestamp to `03:42:02 +0530`. Now it falls on the previous UTC date at 22:12:02. Expand the search across midnight. Look for the initial authentication record, session identifier and device history. A background token renewal and an interactive sign-in can produce very similar account activity.

Keep the original timestamps and offsets alongside the converted values. If a source omitted its offset, check its configured timezone and compare a known test login with a trusted clock. Don't silently assign the collector's timezone to the event.

Close the investigation with the evidence you actually have. One correlated morning session explains two rows. A separate overnight session on an unfamiliar device still belongs in the review queue.

[NIST log management guide](https://csrc.nist.gov/pubs/sp/800/92/final) · [Python 3.7 date and time handling](https://raw.githubusercontent.com/python/cpython/v3.7.5/Doc/library/datetime.rst)
