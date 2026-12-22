---
id: hur-2015-kali-light
status: draft
archive_year: 2015
category: Kali Linux
labels:
- Kali Linux
- Xfce
- Linux desktops
description: Decide between Kali 2.0 with GNOME and the Light image using a repeatable desktop workload, available memory and signs of disk activity.
---

# Kali Linux 2.0 on an old laptop — when to choose Light

A laptop with 1 GB of RAM clears the 768 MB minimum Kali quotes for a full GNOME 3 session. Will it still be pleasant to use with a PDF manual, a browser and two terminals open?

The installer can't answer that. For an older teaching machine I'd start with the Light image, then make it earn the place by running an entire lesson. A quick boot to an empty desktop is a particularly flattering test.

## What arrived on 11 August

Kali Linux 2.0, code-named Sana, moves to a Debian Jessie base and a 4.0 kernel. The release brings a new desktop setup and a rolling approach to package updates. Alongside the full release the project offers a smaller image with Xfce and a selection of programs.

Those are two separate savings. Leaving programs out can save download and disk space. A desktop with fewer demands can leave more working memory for the applications you actually open. An unused program sitting on disk usually costs you very little RAM. A browser tab displaying a large manual can cost quite a bit.

## Give each desktop the same afternoon

Use a spare machine or separate test guests with identical memory settings. Have a local copy of the lesson, an editor and the same browser available in both. Record which packages you had to add. Keep the same exercise files and update state throughout the comparison.

Open the manual, search for a word on its last page, switch to the editor and type a sentence. Return to the browser. Repeat the trip a few times. In a terminal with the procps utilities installed, take a look while you work.

```bash
free -m
vmstat 1 6
```

Linux uses spare memory to keep recently accessed files handy. A small amount labelled free can simply mean the cache is doing its job. On systems showing an available estimate, that figure gives a better idea of the room left for new work.

In vmstat, look at the si and so columns for swap activity. The first line of figures summarises a longer period since boot. Read the following samples alongside what happens to your keystrokes.

## A pause worth investigating

Imagine the manual takes five seconds to open on both desktops the first time and opens promptly on the second visit. Disk reads and a warm cache could account for that difference. Now suppose switching back to the editor stalls every time on one guest, with repeated swap traffic as you switch. Try closing the browser and repeating the exercise. A change there is more useful than the size of the original download.

No swap configured? Those columns can stay at zero even when you're short of memory. Check the swap total in free and watch for applications disappearing under pressure.

I'd choose Light if it finishes the exercise comfortably and the missing packages are easy to supply. If the only copy of a required program is waiting on a slow connection, prepare it before class. The fastest desktop in the room is little consolation to the student still waiting for a download.

[Kali 2.0 release notes](https://www.kali.org/blog/kali-linux-2-0-release/) · [vmstat counters](https://man7.org/linux/man-pages/man8/vmstat.8.html) · [Memory figures in free](https://man7.org/linux/man-pages/man1/free.1.html)
