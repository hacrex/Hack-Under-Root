---
id: hur-2018-parrot-file-times
status: draft
archive_year: 2018
category: Digital forensics
labels:
- Digital forensics
- Parrot OS
- Linux
description: Copy a disposable file twice and compare Linux timestamps. Find out which times survive a copy and why matching contents cannot date an event.
---

# Why a copied file looks newer in a Parrot OS forensics lab

Two files contain the same text. One appears to have been modified this morning, the other last month. Before turning those times into a timeline, ask how the second file got onto your Parrot OS workstation.

An ordinary copy can manufacture the very timestamp you're trying to explain.

## Make your own confusing evidence

Try this in a new empty directory on a Linux filesystem with GNU coreutils. Use invented files throughout. For an actual investigation, follow your acquisition procedure and work on authorised copies.

```bash
printf 'sample run\n' > original
touch -t 201804031015 original
cp original ordinary
cp -p original preserved
stat -c '%n | %y | %z' original ordinary preserved
cmp original ordinary
```

The first time on each line is the last data modification time. The second is the last inode status change time. `touch` gives the original a modification time of 10:15 on 3 April in the local timezone. A plain copy normally shows the time you ran the exercise. With `-p`, GNU cp attempts to preserve the original modification time along with other attributes.

Check that `cmp` finishes silently with status zero. The ordinary copy can match every byte while showing a different modification time. Now look at the last column for the preserved copy. Creating the new file and setting its attributes changes its status. Linux ctime describes that kind of change. Reading it as a creation date can put a whole investigation on the wrong day.

## What if the times differ by exactly five and a half hours?

Try displaying one file twice.

```bash
TZ=UTC stat -c '%y %Y' original
TZ=Asia/Kolkata stat -c '%y %Y' original
```

With timezone data installed, the readable time moves by five hours and thirty minutes. The integer seconds stay the same. You changed the display, leaving the recorded instant alone.

Keep the original timestamp, timezone information, copy method and acquisition notes together. If a file turns up at 10:15 and an application log shows 04:45, establish the log's timezone before describing two events. It might be one event seen from two desks.

[GNU file timestamps](https://www.gnu.org/software/coreutils/manual/html_node/File-timestamps.html) · [NIST forensic handling guide](https://csrc.nist.gov/pubs/sp/800/86/final)
