---
id: hur-2021-linux-idmapped-mounts
status: draft
archive_year: 2021
category: Linux
labels:
- Linux
- Filesystems
- Containers
description: Read the numeric owners and inode numbers of a file through two mounts. See how Linux 5.12 can share a project without rewriting its ownership.
---

# Linux 5.12 can show two owners for the same file

You unpack a project on a build machine. The files belong to user 1000. The build runs as user 2000. Changing ownership across the whole tree fixes today's job and leaves tomorrow's developer with the same problem in reverse.

Linux 5.12 introduces ID-mapped mounts. On a supported filesystem, an administrator can present a different view of file ownership at a particular mount. The other path to the files can keep its original view.

## Look at one file through both paths

Imagine a prepared lab where the administrator has exposed an ext4 project through two mounts. One is ordinary. The other maps the project owner's ID to 2000 for the build. Here is a read-only comparison using GNU stat.

```bash
stat -c '%d %i %u %a %n' \
  /srv/project/notes.txt \
  /srv/build-view/notes.txt
```

The columns show the device number, inode number, numeric owner, permission bits and name. An illustrative result might look like this.

```text
2050 817 1000 640 /srv/project/notes.txt
2050 817 2000 640 /srv/build-view/notes.txt
```

The first two numbers match because both names reach the same underlying file. The different owner numbers show how each mount presents that file. Mode 640 gives the owner read and write access, the group read access and everyone else neither.

For a process running as 2000, those owner permissions can apply through the second path. Other checks still matter. A read-only mount can prevent a write, and the process needs permission to traverse each directory leading to the file.

## The copy you didn't make

Try this thought experiment before handing the view to a build job. The job truncates `notes.txt` in its working directory. What will the developer read?

An empty file. Both paths still reach inode 817. If the job needs to rewrite inputs freely, give it a disposable copy or a separate working tree. Translating ownership doesn't isolate file contents.

The payoff grows when the project contains hundreds of thousands of files. A recursive ownership change has to visit the tree and change metadata. A mapping attaches to the mount. Before relying on it, check the running kernel, filesystem and mount tooling together. Installing a 5.12 kernel alone cannot create that second view.

[Linux 5.12 ID mapping overview](https://kernelnewbies.org/Linux_5.12) · [Mount attributes and filesystem support](https://man7.org/linux/man-pages/man2/mount_setattr.2.html)
