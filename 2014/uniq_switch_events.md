---
id: hur-2014-uniq-switch-events
status: draft
archive_year: 2014
category: Linux
labels:
- Linux
- Networking
- GNU Coreutils
description: Count port events and consecutive runs separately so a busy interface cannot disappear into a misleading log summary.
---

# Why uniq -c counts the same switch port twice

Port 7 appears at the top of your event report with a count of two. A few lines farther down, there it is again. Is the switch repeating messages or is the command wrong?

Keep the order of the events for a moment. Two consecutive reports and two reports an hour apart tell different stories. GNU `uniq` gives you a cheap way to keep that distinction, provided you know what it counts.

## Read the log in arrival order

Suppose you've extracted the port name from each event for a single switch. In an empty directory, make a tiny sample.

```bash
printf '%s\n' p7 p7 p3 p5 p7 p7 p7 > events
uniq -c events
```

The counts in order are 2, 1, 1 and 3. Each time a different name appears, the previous run ends. You can see that p7 had two runs separated by events on other ports. You still have no idea how much time elapsed between them.

## Which port generated the most messages?

```bash
LC_ALL=C sort events | uniq -c | sort -nr
```

Now p7 heads the list with five. The first sort brings every copy of the same name together. The final numeric sort puts the biggest total first. Try substituting `sort -u` for the first sort and see why every count collapses to one.

There's one more trap in a real switch room. Port 7 on the ground floor and port 7 upstairs can have the same label. Keep the switch name alongside the port when you extract the fields, for example `floor2 p7`. Otherwise the busiest port in your report may be a collection of quiet ones.

Use the totals to choose where to look. Go back to the timestamped events to decide whether you're seeing link changes, duplicate notifications or a perfectly ordinary burst of traffic.

[GNU Coreutils 8.22 manual](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L5038)
