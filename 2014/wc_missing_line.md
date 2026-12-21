---
id: hur-2014-wc-missing-line
status: draft
archive_year: 2014
category: Linux
labels:
- Linux
- Text processing
- GNU Coreutils
description: Inspect the final byte of a server list and prevent two hostnames from merging when you concatenate exports.
---

# Why wc -l gives 99 for a file with 100 records

A server inventory opens in your editor with the cursor on line 100. Run `wc -l` and you get 99. Before you spend the afternoon looking for a missing machine, check the last byte.

GNU `wc -l` counts newline characters. An editor can display a final piece of text without a newline as a perfectly readable line. The difference gets expensive when you join that file to the next one.

## A two-machine inventory

Run this in an empty directory on Linux. The missing newline after web02 is deliberate.

```bash
printf 'web01\nweb02' > west
printf 'db01\n' > east
wc -l west
tail -c 1 west | od -An -tx1
cat west east
```

The count is one. The hex byte is `32`, the ASCII code for the digit 2. A newline would appear as `0a`.

Read the combined output carefully. The second hostname now reads `web02db01`. If this list feeds a maintenance job, two perfectly good machines have just disappeared behind one very strange name.

## Repair only the broken boundary

For this known text sample you can append the missing separator and inspect the result immediately.

```bash
printf '\n' >> west
cat west east > combined
cat -n combined
wc -l combined
```

You should see three separate hosts. Add that same newline a second time and you introduce a blank record. That's why blindly putting an extra line between every pair of exports can trade one counting error for another.

Fix the exporter to finish each hostname with a newline. For a shell loop, `printf '%s\n' "$host"` makes the separator explicit. This rule assumes one hostname per record. A CSV export with quoted multiline fields needs a CSV reader before you can say how many records it contains.

[GNU Coreutils 8.22 manual](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L3739)
