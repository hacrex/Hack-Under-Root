---
id: hur-2016-bash-windows-lines
status: draft
archive_year: 2016
category: Windows 10
labels:
- Windows 10
- Bash
- Text processing
description: Reproduce a Windows line ending problem with two tiny text files. Inspect the bytes, check the fix and choose a safe place for shared files.
---

# Bash on Windows can see the file. Why can't grep find the line?

You open an order list in a Windows editor. The last line says PAID. You open Bash on the same PC, type `grep -x PAID orders.txt` and get absolutely nothing.

Try leaving out the x. If PAID suddenly appears, you've learnt something useful. The letters are there. Something else may be sharing the line.

The Bash on Ubuntu on Windows beta makes this particularly easy to run into. You can use familiar Linux programs on files kept on a Windows drive. Each program still has its own idea of what makes a complete line.

## Put the problem in a directory of its own

In Bash, start in an empty scratch folder. These two commands make the same little list using two different conventions. You can reproduce the whole exercise on Linux as well.

```bash
printf 'OPEN\r\nPAID\r\n' > desk.txt
printf 'OPEN\nPAID\n' > till.txt
grep -x PAID desk.txt
echo "$?"
grep -x PAID till.txt
echo "$?"
```

In an ordinary interactive Bash session with GNU grep, expect a 1 from the first check. The second prints PAID followed by a status of 0. The question mark gives the exit status of the command you just ran. Read it before running anything else.

Both files can look identical in a terminal. Ask for the characters by name instead.

```bash
od -An -t c desk.txt
od -An -t c till.txt
```

The first file has a carriage return followed by a newline after each word. The second has only a newline. When grep takes a line from the first file, the carriage return remains after the D. An exact match against four letters has to fail. Dropping the exact match option would also accept UNPAID, a fairly expensive way to repair a billing report.

## Make a copy you can compare

For this known text format, use GNU sed to remove a carriage return only when it appears at the end of a line. Keep the incoming file intact.

```bash
sed 's/\r$//' desk.txt > clean.txt
cmp clean.txt till.txt && echo 'Same bytes'
grep -x PAID clean.txt
```

The comparison should print Same bytes through the echo command. The last line should now match. Try adding a space after PAID in the Windows-style sample. The conversion still deals with the carriage return, but the space survives. Ask whether the supplier uses fixed-width columns before stripping anything else.

## Where to keep the real report

For the original Windows 10 beta, put a file you intend to edit from both sides in a normal Windows folder. A folder named Reports at the root of the C drive appears as `/mnt/c/Reports` in Bash. Microsoft warns against using Windows applications to modify the Linux installation's internal files under AppData.

I'd keep a three-line sample with OPEN, PAID and UNPAID beside the import script. Ask the accounts clerk how many entries should be paid. If the answer ever changes from one to two, you've caught a much bigger problem than a stray character.

[Microsoft's 2016 file handling guidance](https://devblogs.microsoft.com/commandline/do-not-change-linux-files-using-windows-apps-and-tools/) · [GNU grep matching options](https://man7.org/linux/man-pages/man1/grep.1.html) · [GNU sed escapes](https://man7.org/linux/man-pages/man1/sed.1.html)
