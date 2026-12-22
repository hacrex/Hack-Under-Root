---
id: hur-2016-kali-ten-tools
status: draft
archive_year: 2016
category: Kali Linux
labels:
- Kali Linux
- Command line
- Lab exercises
description: Use ten everyday commands to reconcile a small device register on Kali. Catch a repeated entry and a missing device that cancel each other out.
---

# Ten Linux tools to keep when you retire a BackTrack worksheet

The old BackTrack handout says to open a menu that doesn't exist on the new Kali desktop. The student spends ten minutes looking for the icon. Nobody has asked yet what the exercise was meant to find.

Give the class a small mystery instead. The equipment register lists four machines. A technician returns a sheet with four check-ins. One machine is missing. Which one?

Kali's rolling releases make this a good time to keep the useful part of the handout and throw away the screenshots. Here are ten ordinary Linux tools that work together on one job. You can do the lesson entirely offline.

## Read the sheet before counting it

In an empty directory on a GNU/Linux guest, use Bash to create two pieces of sample data. The check-in file has a name and a room on every line, with one space between them.

```bash
printf '%s\n' pc01 pc02 pc03 pc04 > register
printf '%s\n' 'pc03 lab' 'pc01 lab' 'pc03 lab' 'pc04 store' > returns
export LC_ALL=C
cat returns
wc -l register returns
grep -n '^pc03 ' returns
```

**1. cat** shows the original order. **2. wc** counts newline characters, four in each file. **3. grep** gives you lines 1 and 3 for pc03. The space after the name keeps pc030 out of that answer.

The wrong assumption was that every line represented a different machine. Don't delete the second pc03 yet. It might be evidence of two visits.

## Make the comparison fair

```bash
cut -d ' ' -f1 returns > names
sort names > ordered
uniq -c ordered
sort -u names > seen
comm -23 register seen
```

**4. cut** takes the first field. **5. sort** brings identical entries together. **6. uniq** counts adjacent repetitions, so you should now see two for pc03. Try it against the unsorted names and notice how easily those visits escape the count.

**7. comm** compares two sorted lists. Here the register is already in order. Suppressing columns two and three leaves the names found only in the register. Expect pc02. The common language setting keeps the ordering consistent across the commands.

## Give the instructor a report worth reading

```bash
awk '{count[$2]++} END {for (room in count) print room, count[room]}' returns | sort
sed 's/^pc/Desk /' seen
diff -u register seen
```

**8. awk** counts three visits in the lab and one in the store. **9. sed** gives the displayed names a friendlier label while leaving your comparison file alone. **10. diff** shows pc02 with a minus sign because the second list lacks that line. Its exit status of 1 means it found a difference. That's a successful lesson.

Replace the second pc03 with pc05 and repeat the exercise from the first cut command. You still have four returns. This time even the number of distinct names agrees with the register. The final comparison should show both a missing machine and an unexpected one.

I'd give full marks to the student who asks whether a label was copied incorrectly before reporting a missing computer.

[Kali release history](https://www.kali.org/releases/) · [GNU core utilities](https://www.gnu.org/software/coreutils/manual/coreutils.html) · [Comparing files with diff](https://man7.org/linux/man-pages/man1/diff.1.html)
