---
id: hur-2019-parrot-report-locale
status: draft
archive_year: 2019
category: Parrot OS
labels:
- Parrot OS
- Bug reports
- Linux
description: Reproduce a sorting discrepancy with three invented filenames and a clean environment. Find the missing detail before sharing a technical report.
---

# The Parrot 4.6 bug report that changes with your locale

Two people run the same command on the same three lines. Each sends a screenshot. The first insists the output is wrong. The second can't get it to fail.

Ask for the input as text and the rules used to sort it. A screenshot leaves both open to interpretation.

## Reduce the report to three lines

On a Parrot 4.6 workstation with GNU sort, make a disposable example. It contains no client records, internal names or terminal history.

```bash
printf '%s\n' report-2 report-10 report-1 > names.txt
LC_ALL=C sort names.txt
LC_ALL=C sort -V names.txt
```

The first command orders the suffixes as 1, 10, 2. After the shared prefix, the character 1 comes before 2. With version sorting, the numeric runs take the order 1, 2, 10. Both results are reproducible on one machine.

If a report promises ascending issue numbers and silently uses plain text sorting, you now have enough to write a useful regression case. Include the expected order and explain that the suffix is a number. If those are opaque identifiers whose documented order is bytewise, the first result may be exactly right.

## Change one more detail

Replace the sample with `Alpha`, `alpha` and `Beta`. Compare plain `sort` under the desktop's usual locale with `LC_ALL=C sort`. The C locale puts both uppercase initials ahead of the lowercase one. A language-aware collation may put the two spellings of Alpha together. If the outputs match, record that too. Different machines sometimes share the same effective locale.

Capture `locale` and `sort --version` alongside the commands. Check for a shell alias with `type sort` if a colleague still gets a different result. An alias could add an option that a script never sees.

When preparing a report for a maintainer, send the tiny fixture and the two results. Leave the complete client export at home. The maintainer can paste three lines into a test, run it on another distribution and see precisely which part of the disagreement survives.

[Parrot 4.6 release](https://parrotsec.org/blog/2019-04-26-parrot-4-6-release-notes/) · [GNU sort comparison rules](https://www.gnu.org/software/coreutils/manual/html_node/sort-invocation.html)
