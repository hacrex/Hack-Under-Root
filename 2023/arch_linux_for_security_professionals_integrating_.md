---
id: hur-2023-arch-orphan-review
status: draft
archive_year: 2023
category: Arch Linux
labels:
- Arch Linux
- Package Management
- Workstations
description: Read Arch package install reasons and optional dependencies before cleaning up a shared lab workstation.
---

# Why a tool you use every day appears in pacman's orphan list

You open a terminal every morning and call a JSON formatter from a small local script. On Friday the same formatter turns up in `pacman -Qdt`. Pacman has a very good memory for package relationships and absolutely no idea what's in your shell history.

A tool installed as a dependency can outlive the application that pulled it in. If your own script lives outside the package database, removing the application also removes the last recorded reason to keep that tool.

## Inspect one name before making a list

On the Arch lab machine, start with read-only queries. Here `jq` is an example. Substitute a name from your actual output.

```bash
pacman -Qdt
pacman -Qi jq
pacman -Ql jq
pacman -Qm
```

Read the install reason, required-by and optional-for fields. The first query narrows the results to dependency installs no installed package currently requires or optionally uses. Repeating the `-t` flag broadens the search to include packages with optional users. That difference matters for a plugin that only gets used during a monthly export.

The last command lists packages absent from the configured sync databases. An intentionally installed local package can be foreign and still be essential. A repository change can alter that list without changing a single file on disk.

## Give the dependency an owner

Check the workstation setup notes, local scripts and scheduled jobs with the person who maintains them. If the formatter has become a direct requirement, an administrator can record that decision with `sudo pacman -D --asexplicit jq`. This changes the recorded installation reason. Verify it with `pacman -Qi jq` and rerun the orphan query.

For a classroom image, add the tool to the package list used to rebuild the machine. The database change fixes one workstation. A clean rebuild followed by a sample export tells you whether the next class will get the tool too.

[Pacman query and database options](https://man.archlinux.org/man/pacman.8)
