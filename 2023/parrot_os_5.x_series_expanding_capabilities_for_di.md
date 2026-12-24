---
id: hur-2023-parrot-symlink-copy
status: draft
archive_year: 2023
category: Linux
labels:
- Linux
- Parrot OS
- Digital Forensics
description: Compare copying a symbolic link with copying its target in a disposable Parrot OS exercise and catch a misleading match.
---

# Two copies of a case folder open the same file. Did both preserve the evidence?

A folder contains a report named `current.txt`. You open it in two working copies and read exactly the same sentence. In one copy the name still points at another file. In the other it has become an independent document.

That distinction matters when you're trying to explain how a reporting application chose the file marked current. Rehearse it on invented data before working with any real case material.

## Build the smallest possible example

Use GNU coreutils on a Parrot 5.x lab system and a fresh, empty working directory. The following commands create two small practice trees.

```bash
mkdir source
printf 'revision A\n' > source/report.txt
ln -s report.txt source/current.txt
cp -a source preserved
cp -RL source expanded
ls -l preserved/current.txt expanded/current.txt
readlink preserved/current.txt
cmp preserved/current.txt expanded/current.txt
```

The archive copy preserves the relative symbolic link. The recursive copy with `-L` follows the link and stores a regular file. The `readlink` command prints `report.txt`. An ordinary byte comparison succeeds silently because opening the preserved name follows the link too.

## Change only a working copy

Write a second line to `preserved/report.txt` and read `preserved/current.txt` again. You'll see the change through the link. Make the same edit to `expanded/report.txt` and its copy of `current.txt` will still contain the original sentence.

A relative link resolves from its containing directory. Copying that link alone into a different layout can leave it dangling or point it at an unrelated file of the same name.

Document object type, path and link destination alongside any content comparison. For real evidence, keep the acquired original protected and follow the approved acquisition and chain-of-custody procedure. This little exercise tests a copying assumption. It doesn't preserve every property of an original filesystem.

[GNU copy options](https://www.gnu.org/software/coreutils/manual/html_node/cp-invocation.html)
