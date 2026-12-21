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

## Think about the gap between files

When you print two files one after the other, `cat` copies their bytes in sequence. It doesn't know that the first came from one office and the second came from another. Whatever separates the last record in the west office from the first record in the east has to be present in the data.

It helps to draw the boundary on paper. In the example below we'll use LF for the line feed byte. The vertical bar shows where the first file ends. It takes up no space on disk.

```text
west                    east
web01 LF web02       |  db01 LF
web01 LF web02 LF    |  db01 LF
```

Both versions can look the same when you open west in an editor. The first version puts the digit 2 directly against the letter d after the join. The second leaves a complete separator between them. One byte decides whether your maintenance list contains two lines or three.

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

## The check that can pass a bad merge

There's a tempting sanity check for a large inventory. Add up the individual line counts and compare that sum with the count of the combined file.

```bash
wc -l west east
cat west east | wc -l
```

The two totals agree. West contributes one newline and east contributes one. The combined file contains exactly two. You can account for every newline without accounting for every hostname.

For a file that must contain one host per line, inspect the last byte of each nonempty input before joining. An empty file has no last byte. Treat it as a separate question for whoever supplied the inventory. Adding a newline to it would manufacture a blank host record.

[How GNU cat joins files](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L1487)

## Repair only the broken boundary

For this known text sample you can append the missing separator and inspect the result immediately.

```bash
printf '\n' >> west
cat west east > combined
cat -n combined
wc -l combined
```

You should see three separate hosts. Add that same newline a second time and you introduce a blank record. That's why blindly putting an extra line between every pair of exports can trade one counting error for another.

If you control the job that consumes the list, keep the expected host count from the inventory system as an independent check. A file with all its line endings in place can still be missing a whole office.

Fix the exporter to finish each hostname with a newline. For a shell loop, `printf '%s\n' "$host"` makes the separator explicit. This rule assumes one hostname per record. A CSV export with quoted multiline fields needs a CSV reader before you can say how many records it contains.

[GNU Coreutils 8.22 manual](https://github.com/coreutils/coreutils/blob/v8.22/doc/coreutils.texi#L3739)
