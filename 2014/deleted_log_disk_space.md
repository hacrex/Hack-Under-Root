---
id: hur-2014-deleted-log-disk-space
status: draft
archive_year: 2014
category: Linux
labels:
- Linux
- Linux storage
- GNU Coreutils
description: Find a deleted file held open by a process and see exactly when Linux can reclaim the space.
---

# Deleted a Linux log but df still says the disk is full?

The giant log disappears from the directory. The disk alarm keeps ringing. If the service still has the file open, it can keep adding lines to a file you can no longer reach by its old name.

A directory walk with `du` has no name left to follow. The filesystem still accounts for those blocks in `df`. You can see the same thing happen without touching a service or filling a disk.

## Hold a file open yourself

Start a fresh Bash shell in an empty directory on Linux with /proc mounted. File descriptor 9 is reserved for this little experiment.

```bash
dd if=/dev/urandom of=demo.log bs=1M count=4
exec 9>>demo.log
rm demo.log
ls -l /proc/$$/fd/9
printf 'still logging\n' >&9
tail -c 14 /proc/$$/fd/9
```

Look for `(deleted)` beside the path. The last command reads the fourteen bytes you just wrote, including the newline. The shell kept its handle even as you removed the only name.

```bash
exec 9>&-
```

Closing that descriptor lets Linux reclaim the file if there are no other links or open references. On a busy disk the difference in `df` can vanish into ordinary background activity.

## Find the writer before restarting anything

On a server you administer, `lsof +L1` lists open files with a link count below one. Your permissions may hide other users' processes. Check the size, device and process ID against the filesystem raising the alarm. A small deleted temporary file on another mount can waste half an hour here.

Use the service's documented log reopen procedure. Check that fresh requests reach the new log and the old handle disappears. If the handle was never there, look for another explanation, including files hidden under a mount point.

[Linux unlink semantics](https://man7.org/linux/man-pages/man2/unlink.2.html)

[GNU Coreutils 8.22 manual](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L11365)
