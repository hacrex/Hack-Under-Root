---
id: hur-2023-chatgpt-python-fold
status: draft
archive_year: 2023
category: Python
labels:
- Python
- ChatGPT
- Time Zones
description: Test generated Python with the repeated hour in New York and learn when wall-clock subtraction differs from elapsed time.
---

# ChatGPT wrote a time calculator. Why did a paid hour disappear?

The engineer starts a call at 1:30 am and ends it at 1:30 am. The invoice says zero minutes. Before asking ChatGPT to round every short call up to an hour, look at the time zone and the date.

On 5 November 2023 in New York, the clock passes through 1:30 twice. An hour of work fits between those two readings.

## Give the generated function an awkward input

Try this with Python 3.11 and an installed IANA time zone database. Both values deliberately share the same `ZoneInfo` object.

```python
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

ny = ZoneInfo("America/New_York")
a = datetime(2023, 11, 5, 1, 30, tzinfo=ny, fold=0)
b = a.replace(fold=1)
print(a.isoformat(), b.isoformat())
print(b - a)
print(b.astimezone(timezone.utc) - a.astimezone(timezone.utc))
```

The offsets are minus four and minus five hours. Direct subtraction gives zero because Python ignores the common time zone object when subtracting those two aware datetimes. Converted to UTC, the readings are 05:30 and 06:30. The last line gives one hour.

That's a useful review technique for generated code. Write down the expected duration independently, then give the function a case where ordinary test data and elapsed time disagree.

## What did the phone system actually save?

If the call record contains only two local clock readings, the program may have no evidence that the call crossed the change. Forcing `fold=1` on every end time would overcharge a genuine short call during the first occurrence.

Preserve the original instant and offset at ingestion. Keep the local zone for invoice display. Test an ordinary day and a call spanning midnight too. When the source loses the distinction, send that record for reconciliation instead of letting a convenient default decide the bill.

[Python 3.11 datetime arithmetic](https://docs.python.org/3.11/library/datetime.html) · [ZoneInfo and fold](https://docs.python.org/3.11/library/zoneinfo.html)
