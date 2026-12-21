---
id: hur-2014-linux-rename-exchange
status: draft
archive_year: 2014
category: Linux
labels:
- Linux
- Filesystems
- C
description: Exchange two scratch files with renameat2 and compare the names, inode numbers and the data an already open reader receives.
---

# Linux 3.15 can swap two filenames. What happens to an open file?

You have two directories of price lists. One is called live, the other ready. You'd like to put ready into service and keep the old live directory where you can get it back.

Three renames and a temporary name will do it on a quiet machine. On a busy one, there's an awkward moment after you move live out of the way. Somebody opening live at just that moment can find nothing there.

Linux 3.15 adds a useful operation for this job. The new `renameat2` system call accepts a flag called `RENAME_EXCHANGE`. When both names exist on the same supported filesystem, the kernel can exchange them in one operation. There's still a question for the program that opened the price list five minutes ago.

## Keep a reader open during the swap

Try this with two small files in a new empty scratch directory. You'll need a Linux kernel and filesystem supporting exchange, a C compiler and Linux headers that define the system call and flag. A distribution can ship a new kernel before its development headers catch up.

Save the following as swap.c. The example uses the system call directly and prints an error if the exchange fails.

```c
#define _GNU_SOURCE
#include <fcntl.h>
#include <linux/fs.h>
#include <stdio.h>
#include <sys/syscall.h>
#include <unistd.h>

int main(void) {
    long result = syscall(SYS_renameat2, AT_FDCWD, "live",
                          AT_FDCWD, "ready", RENAME_EXCHANGE);
    if (result == -1) {
        perror("exchange");
        return 1;
    }
    return 0;
}
```

Compile it, open the old list on descriptor 8 in Bash and leave that descriptor open.

```bash
cc -Wall -o swap swap.c
printf 'tea 12\n' > live
printf 'tea 15\n' > ready
exec 8<live
ls -i live ready
./swap && ls -i live ready
cat live
cat <&8
exec 8<&-
```

If you see an error, stop interpreting the output as a successful exchange. Missing definitions at compile time point to the headers. An unsupported system call or an unsupported flag at runtime calls for a check of the running kernel and filesystem. Don't substitute the three moves in a live deployment just to get past the error.

## Why two customers can still see different prices

On success, the numbers printed by `ls -i` trade places. The numbers identify the underlying files on this filesystem. The name live now leads to the file that says tea 15. A fresh open by cat reads that price.

Descriptor 8 was attached to the other file before the exchange. Reading through it still gives you tea 12. The program never went back to the directory to ask what live means now. A long-running server that keeps its price list open can behave exactly like that reader.

## The limit of one atomic operation

Suppose a request reads the description from live/items, does some work and then opens live/prices. A swap between those two opens can give the request an old description and a new price. Each individual lookup succeeded. Together they produced a pair you never intended to publish.

For a multi-file catalogue, give each release a distinct directory and let a request choose its release once. Keep that directory available until readers finish. A program that works with directory descriptors can also open the directory once and resolve its files relative to that handle.

Ask the operator to check a fresh request and one that was already under way. If the application needs every customer to switch prices at the same instant, that decision belongs in the application as well as the filesystem.

[Linux 3.15 implementation](https://github.com/torvalds/linux/blob/v3.15/fs/namei.c#L4190) · [rename and exchange semantics](https://man7.org/linux/man-pages/man2/rename.2.html)
