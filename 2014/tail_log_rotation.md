---
id: hur-2014-tail-log-rotation
status: draft
archive_year: 2014
category: Linux
labels:
- Linux
- Linux logs
- GNU Coreutils
description: Follow a Linux log through a rename and replacement, and see why two terminals watching the same path can show different requests.
---

# Why tail -f goes quiet after log rotation

You're watching the access log while a colleague refreshes a page. At midnight the terminal goes quiet. Open the very same log in another window and there are all the requests.

On GNU systems, plain `tail -f` normally follows the file it opened. A log rotator can move that file to another name and put a fresh file at the familiar path. For a live watch across that switch, try `tail -F`.

## What happens at midnight

Follow a single request through an ordinary rename-based rotation. Just before midnight the reader and the web server both have access.log open. Call that file A. The rotator renames it to access.log.1 and creates a new access.log, file B.

At this instant the name on disk has changed twice. Neither of the programs that opened A has had to do anything. If the server hasn't reopened the log yet, a request arriving a second after midnight can still land in yesterday's file.

| Event | Where the writer sends a line | Where a fresh reader looks |
|---|---|---|
| Before rotation | A | A |
| After the rename and replacement | A until the writer reopens | B |
| After the writer reopens | B | B |

The awkward interval is the middle row. If you start a second terminal there, you can watch the old file grow while the new one stays empty. After the writer reopens, the original terminal can be the one that falls silent.

GNU tail has to decide what it's loyal to. Following the descriptor keeps it attached to A. Following the name lets it discover B. The right choice depends on whether you're investigating the handover or watching the latest traffic.

## Watch the two readers disagree

Open three terminals in the same empty scratch directory. In the first, create the file and start the ordinary reader.

```bash
printf 'before rotation\n' > access.log
tail -f access.log
```

Once the first line appears, start the second reader in another terminal.

```bash
tail -F access.log
```

Wait until both readers show the opening line. Then use the third terminal to play the part of the rotator and the web server.

```bash
mv access.log access.log.1
printf 'new request\n' > access.log
printf 'late request\n' >> access.log.1
```

Give the readers a few seconds. The first can still show the late request. The second should find the new request once it reopens the name. Depending on timing it may also catch the late write. Stop both readers with Ctrl+C.

## Where would you look for a missing request?

Search both sides of the rotation boundary. The capital F combines following by name with retrying when the path is missing. It helps when a file briefly disappears between rename and creation.

There's a second question worth asking during a real incident. Which file is the server writing to? Run `ls -li access.log*` twice while making a request. If the old file keeps growing, switching your terminal to the new name hides the problem. Check the server's log reopen settings before changing the rotation schedule.

## If the inode never changes

Some rotation jobs make a copy of the old contents, then shorten the original file to zero. In that case the path still names A. When tail notices a size smaller than its current position, it can resume from the beginning of the shortened file.

There's a window between finishing the copy and shortening the original. A line written during that window can be absent from both the saved copy and the shortened log. Changing a display option won't recreate it.

For a handover test, send three requests with distinct harmless query strings, one before, one during and one after rotation. Check that the log format records the query string first. Locate all three in the saved files and the current one. That's better evidence than seeing the terminal start scrolling again.

[GNU Coreutils 8.22 manual](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L3047)
