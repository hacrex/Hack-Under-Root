---
id: hur-2022-kali-empty-globs
status: draft
archive_year: 2022
category: Linux
labels:
- Linux
- Kali Linux
- Zsh
description: Distinguish shell expansion from a broken command and make an empty report folder easy to handle on Kali Linux.
---

# Why Kali's Zsh stops at “no matches found” before your command runs

A colleague hands you a one-line report check. It works after lunch when there are five CSV files. Run it at nine in the morning and Kali prints `zsh: no matches found: *.csv`. Reinstalling the reporting tool won't change a thing. The shell hasn't started it yet.

## Give both shells an empty directory

On a Kali workstation with Bash and Zsh, try this small exercise from a writable directory. It uses a temporary folder and removes that empty folder afterwards.

```bash
work=$(mktemp -d) || exit 1
(
  cd "$work" || exit 1
  zsh -f -c 'printf "<%s>\n" *.csv'
  bash --noprofile --norc -c 'printf "<%s>\n" *.csv'
)
rmdir "$work"
```

With ordinary defaults Zsh reports an unmatched pattern. Bash hands the literal string `*.csv` to `printf`. Replace `printf` with a program that opens files and the second case may turn into a file error from the program itself. Neither result tells you that a CSV was corrupted.

Kali's change to Zsh as the default interactive shell dates to 2020.4. A fresh 2022 installation can make the difference visible to someone carrying over Bash snippets. The interpreter line in a script still matters when you run the script directly.

## Decide what an empty morning means

For an interactive Zsh check, `files=( *.csv(N) )` gives you an empty array when nothing matches. Inspect `$#files` before handing the filenames to another command. Some tools read standard input when given zero files and appear to hang.

A scheduled export due at eight deserves an explicit error by nine. An on-demand export can simply print “No reports requested.” Put that text in the output so anyone reading a plain terminal transcript can tell the difference without the colour of the prompt.

[Kali 2020.4 shell change](https://www.kali.org/blog/kali-linux-2020-4-release/) · [Kali 2022.1](https://www.kali.org/blog/kali-linux-2022-1-release/) · [Zsh filename generation](https://zsh.sourceforge.io/Doc/Release/Expansion.html)
