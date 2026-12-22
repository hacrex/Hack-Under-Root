---
id: hur-2017-fedora-storage
status: draft
archive_year: 2017
category: Fedora 26
labels:
- Fedora 26
- Storage
- Linux administration
description: Plan a Fedora 26 disk layout by tracing the directory that grows. Compare free blocks, inodes and open files before assigning space to a server.
---

# Fedora 26 has plenty of disk space. Why can't the server write another report?

A 120 GiB computer has 63 GiB free. The accounts program on it can't save a report that takes less than a megabyte.

Those figures can both be right. The useful question is how much free space the program can use **in the directory where it writes**.

Fedora 26 brings the Blivet graphical storage tool into the Anaconda installer as an advanced partitioning option. Before drawing boxes for a new installation, spend a few minutes finding out what the old one actually stores. A layout that works beautifully on an office desktop can make a very awkward reporting server.

## A desktop becomes the branch server

Take an imaginary PC that spent two years in the accounts department. Most of its disk was reserved for staff home directories. The branch has since moved the documents elsewhere and now runs a reporting service under /var.

| Mount point | Size | Available |
|---|---:|---:|
| / | 25 GiB | 3 GiB |
| /home | 80 GiB | 60 GiB |
| /var | 15 GiB | 0 GiB |

Assume three separate filesystems. The service saves its reports in /var/spool. A clerk can still save a spreadsheet in her home directory. Asking her to empty the wastebasket there won't buy the service another byte.

On an existing Linux system, try these queries against directories that exist. Substitute the actual destination for the service you look after.

```bash
df -h / /home /var/spool
df -i /var/spool
```

Read the filesystem and mount point beside each figure. If three arguments produce the same filesystem, you're seeing the same pool of space three times. Adding those numbers would give the machine a very generous imaginary disk.

## When the first answer looks fine

Some filesystems can run out of inodes, the records used to describe files and directories. A spool containing thousands of tiny work files can exhaust those records with plenty of data blocks left. The second command reports inode use where the filesystem supplies meaningful figures.

Suppose both checks show plenty of room. Read the application's exact error message and check the account it runs under. A user quota can stop one service while another keeps writing. Also check the temporary directory. A report generator might assemble the whole document there before moving the finished file to its destination.

If space disappeared after a service filled a log and deleting the file didn't bring it back, check whether a process still has it open. The space can remain occupied until the last open reference goes away.

## Decide what deserves a separate filesystem

Imagine a bad print job suddenly fills /var. With the separate layout, staff may still have room for their own documents. On a shared filesystem the service would have had more room to grow, but a runaway job could consume it all.

For this branch I'd measure the busiest reporting day, include temporary copies and agree on how long to keep completed reports. Then I'd size the storage and set a warning on the filesystem that holds the spool. The installer can draw the boundaries. The month-end print run tells you where they belong.

[Fedora 26 release announcement](https://fedoramagazine.org/fedora-26-is-here/) · [GNU df options](https://man7.org/linux/man-pages/man1/df.1.html) · [Open file lifetime](https://man7.org/linux/man-pages/man2/unlink.2.html)
