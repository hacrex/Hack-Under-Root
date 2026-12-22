---
id: hur-2020-kali-nonroot-redirection
status: draft
archive_year: 2020
category: Kali Linux
labels:
- Kali Linux
- Bash
- Permissions
description: Find out which process opens a redirected file on Kali's non-root desktop. Reproduce a failed write safely and choose the smallest repair.
---

# Kali 2020.1 and the permission error that survives sudo

You put `sudo` in front of a command, press Enter and Bash still says “Permission denied”. Sometimes the command you gave permission to never even started.

Kali 2020.1 moves to an ordinary user by default. That makes a small detail of shell syntax much easier to notice on a fresh installation.

## Watch the shell open the file

In a disposable directory on a normal Linux filesystem, use an ordinary account and Bash. This exercise needs no administrator rights.

```bash
mkdir shell-lab || exit 1
cd shell-lab || exit 1
printf 'old\n' > note
chmod 400 note
( echo 'command started' >&2; echo new ) > note
cat note
```

You should see a permission error and the original word `old`. Look for the missing message `command started`. Bash tried to set up the redirection before running the group. It couldn't open the file for writing, so the first echo never ran either.

Restore write permission on your own sample and repeat.

```bash
chmod u+w note
( echo 'command started' >&2; echo new ) > note
cat note
```

Now the first message goes to standard error on the terminal. Standard output lands in the file, replacing the old contents. That replacement matters. Even a program that later fails can leave an empty file if the shell opened it with `>` first.

## Which part did you elevate?

In a command shaped like `sudo program > file`, your existing shell still handles the redirection. If that shell cannot open the destination, starting the program with greater privileges cannot help.

For a report you own, write to your home directory. If older lab sessions left files owned by root, check `id` and `ls -ld` on the specific file and its parent. Ask the administrator to correct verified ownership mistakes. Changing permissions across an entire home directory can expose files unrelated to the problem.

For an authorised system configuration change, use the site's reviewed editing procedure and validate the result before reloading the service. A root desktop would make the error disappear along with a useful warning about which file you're about to replace.

[Kali 2020.1 account policy](https://www.kali.org/blog/kali-linux-2020-1-release/) · [Bash redirections](https://www.gnu.org/software/bash/manual/html_node/Redirections.html)
