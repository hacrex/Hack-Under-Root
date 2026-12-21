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

## Which window is telling the truth?

Both. The capital F combines following by name with retrying when the path is missing. It helps when a file briefly disappears between rename and creation.

There's a second question worth asking during a real incident. Which file is the server writing to? Run `ls -li access.log*` twice while making a request. If the old file keeps growing, switching your terminal to the new name hides the problem. Check the server's log reopen settings before changing the rotation schedule.

[GNU Coreutils 8.22 manual](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L3047)
