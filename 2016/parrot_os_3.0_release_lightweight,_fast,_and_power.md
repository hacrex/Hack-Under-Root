---
id: hur-2016-parrot-space
status: draft
archive_year: 2016
category: Parrot Security OS
labels:
- Parrot Security OS
- Linux
- Disk usage
description: Compare package sizes with actual free space on a lab machine. Plan room for a working copy and an export before starting a Parrot 3.0 exercise.
---

# Will Parrot Security OS 3.0 leave room for the work?

A student brings an 8 GB flash drive to class. The Parrot image fits on it. So will the sample photographs, the student says, because the photographs take up less space than whatever is left.

That argument works until the first exercise asks everyone to keep the originals, make a working copy and export the results. It also assumes the space left on the stick is somewhere the running system can write.

Parrot Security OS 3.0, called Lithium, draws on Debian's Stretch testing packages. It comes with a sizeable collection of utilities. If you're deciding whether to use it on a small lab PC, start by finding out where the students will actually save their work.

## The directory decides which number matters

On a running Linux system, open a terminal in the folder intended for the exercise. Use a test account and a harmless set of your own pictures in a subdirectory called sample.

```bash
pwd
df -h .
du -sh sample
```

The dot tells df to report the filesystem backing your current directory. The last command asks how much disk space the sample tree occupies. If the destination for the export is on another device, run df against that directory as well.

On a live system the writable area might be temporary. Save a test note and check it after a normal restart of the practice machine before promising students they can carry their work home. If the note disappears, decide on a separate destination before distributing the images.

## Price one lesson in disk space

Suppose the folder has 2,300 MiB available before you copy anything into it. Your instructor's originals are on a different device. These are illustrative sizes.

| Item kept on the lab disk | Space needed |
|---|---:|
| Local originals | 900 MiB |
| Working set | 900 MiB |
| Exported pictures | 620 MiB |

Both copies fit. The export takes the total to 2,420 MiB. You're 120 MiB short even before allowing for temporary files. Deleting the originals halfway through would defeat the point of the lesson.

If you can leave the originals on a separate read-only source, the work and export need 1,520 MiB. That leaves 780 MiB for temporary files and other activity. Check the largest single export during a rehearsal. An editor may keep the old version until the new one is safely written.

## Would removing a few programs help?

On a Debian-based installation, this command lists some large installed packages by their recorded size. The first column is in KiB.

```bash
dpkg-query -W -f='${Installed-Size}\t${Package}\t${Status}\n' |
  awk '$NF == "installed" {print $1, $2}' |
  sort -nr | head
```

These are package estimates. They don't tell you what will become available on the students' destination. If the programs live on a read-only image and the export lives on a separate drive, trimming that image won't add a single byte to the drive.

I'd take a second storage device and keep the exercise intact. When the class finishes, ask one student to open the export on another computer. That's the first time you know the work really made it out of the lab.

[Parrot 3.0 release coverage](https://news.softpedia.com/news/parrot-security-os-3-0-ethical-hacking-distro-is-out-now-ready-for-raspberry-pi-505465.shtml) · [Debian Installed-Size field](https://www.debian.org/doc/debian-policy/ch-controlfields.html#installed-size) · [Debian package queries](https://manpages.debian.org/buster/dpkg/dpkg-query.1.en.html)
