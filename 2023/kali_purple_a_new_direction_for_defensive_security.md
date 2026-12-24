---
id: hur-2023-kali-purple-log-delay
status: draft
archive_year: 2023
category: Security
labels:
- Security
- Kali Purple
- Logging
description: Send one harmless local marker through a defensive lab and separate collection failures from search and timestamp problems.
---

# A Kali Purple dashboard is empty. Where did the test event stop?

The log dashboard is a poor place to start diagnosing a blank dashboard. Give yourself one event that you know exists and a name you can recognise at every handoff.

Kali Purple brings defensive tools together in the 2023.1 release. Which logs actually arrive still depends on the input, collector and destination you configure. For this exercise use a disposable Linux source with a systemd journal and a lab collector you administer.

## Start with a receipt on the source

```bash
tag="hur-check-$(date +%s)-$$"
date -u
logger -t "$tag" "classroom delivery check"
journalctl -t "$tag" --since "5 minutes ago" --no-pager
```

Save the tag and UTC time. The example should produce one recognisable message in the local journal. If it doesn't, check journal permissions and how local syslog messages reach the journal before opening the collector configuration.

Now read the collector's input definition. A collector watching a text file won't automatically see every journal entry. Verify that the marker reached the configured source. Check the sending queue and receiver acknowledgement around that minute.

## The event is indexed but still invisible

Search the lab destination by the message text over a wider interval. Suppose ingestion says 14:02 UTC while the event is listed at 08:32 UTC. A five-and-a-half-hour gap is reason to inspect time zone handling. It doesn't prove a queue held the message for that long.

Compare the raw timestamp and offset with the parsed event time. If the backend has the right instant, inspect the dashboard's data source, time field and saved filters. A chart restricted to alerts can quite reasonably ignore an ordinary informational message.

Repeat with a fresh tag after correcting the first broken handoff. Record how long it takes to appear. Keep this little test separate from detection logic so you can check delivery even on a quiet day.

[Kali Purple announcement](https://www.kali.org/blog/kali-linux-2023-1-release/) · [logger manual](https://man7.org/linux/man-pages/man1/logger.1.html)
