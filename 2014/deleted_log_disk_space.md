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

## Where did the name go?

When a service opens a log, Linux hands the process a small integer called a file descriptor. The service can write through that number thousands of times without looking up the pathname again. Removing the directory entry only changes what the next lookup by name will find.

That leaves you with two separate questions. How much space has the filesystem allocated? And how much of it can you reach by walking the directory tree? Start by giving the tools the same boundary. If the log directory lives under a separate mount, comparing the entire root filesystem with that one directory is misleading.

Suppose a dedicated log filesystem reports 38 GiB used and a complete directory walk accounts for 9 GiB. A deleted 28 GiB log on that device would explain most of the gap. A 28 GiB file on the database disk would explain none of it. The device matters just as much as the filename.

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

The shell variable `$$` expands to the shell's process ID. Under its directory in /proc, the fd directory lists open descriptors. Entry 9 gives you a way to inspect the object you opened before removing the name. After you close it, that entry should disappear.

If you repeat the exercise, try creating a new demo.log after the removal, before writing through descriptor 9. The replacement starts empty. Open it by name and you see the new file. The shell still sends its fourteen bytes to the old one. That is how a service can keep filling a disk while the log you're watching stays stubbornly empty.

Closing that descriptor lets Linux reclaim the file if there are no other links or open references. On a busy disk the difference in `df` can vanish into ordinary background activity.

## Find the writer before restarting anything

On a server you administer, `lsof +L1` lists open files with a link count below one. Your permissions may hide other users' processes. Check the size, device and process ID against the filesystem raising the alarm. A small deleted temporary file on another mount can waste half an hour here.

An illustrative row from the open-file listing might show `web 2317 ... 6w ... access.log.1 (deleted)`. Read 2317 as the process ID and 6w as descriptor 6 open for writing. Several workers can inherit a handle to the same log. Comparing device and inode numbers keeps you from adding the same 28 GiB six times when you total the rows.

If the log matters for investigating an outage, decide whether you need to preserve it before the last writer closes it. Copying a large live file onto the same full filesystem makes the original problem worse. Arrange a separate destination with enough room and follow your log retention procedure.

Use the service's documented log reopen procedure. Check that fresh requests reach the new log and the old handle disappears. If the handle was never there, look for another explanation, including files hidden under a mount point.

[Linux unlink semantics](https://man7.org/linux/man-pages/man2/unlink.2.html)

[GNU Coreutils 8.22 manual](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L11365)
