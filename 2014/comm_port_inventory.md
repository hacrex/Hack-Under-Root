---
id: hur-2014-comm-port-inventory
status: draft
archive_year: 2014
category: Linux
labels:
- Linux
- Networking
- GNU Coreutils
description: Compare two port lists with GNU comm and check for missing or extra entries without sorting port numbers the wrong way.
---

# Which switch ports disappeared from the new inventory?

A switch inventory had four entries yesterday. It still has four today. Would you sign off the change?

Try comparing the names. One port can vanish and another turn up without moving the count by a single line. For two plain lists, `comm` will show you exactly which ones changed.

## Put a swap into the data

Use a fresh directory and a Bash subshell so the sorting rules stay local to the example. These are fictional port labels from one switch.

```bash
(
  export LC_ALL=C
  printf '%s\n' p1 p2 p3 p10 | sort -u > old
  printf '%s\n' p1 p2 p8 p10 | sort -u > new
  comm --check-order -23 old new
  comm --check-order -13 old new
)
```

The first comparison prints p3. The second prints p8. To remember the numbers, think of the three columns you'd get from plain `comm old new`. The left column belongs to the first file, the middle to the second, and the right contains the names they share. Each digit hides a column. Suppressing 2 and 3 leaves yesterday's missing entry on the left.

## Leave p10 before p2

That order looks odd on a patch panel. It's exactly right for this comparison. Under the C locale, p10 comes before p2 because the character 1 comes before 2. A spreadsheet that puts port numbers into human counting order can break the input order `comm` expects. Sort both exports again using the same rules as the comparison.

Here `sort -u` deliberately discards duplicates. If two rows with the same port mean a double booking, investigate those first. And before sending anyone to the cabinet, check what the export includes. A report filtered to connected ports can lose an entry the moment someone shuts down a desktop.

[GNU Coreutils 8.22 manual](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L5221)
