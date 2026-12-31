---
id: hur-2026-linux-immutable-systems-operations
status: draft
category: Linux & OS
archive_year: 2026
labels:
- Linux
- Fedora Silverblue
- Rollback
description: Separate an operating system deployment from user configuration and persistent data before choosing a rollback for a desktop regression.
---

# Fedora Silverblue rolled back. Why is the broken application setting still there?

The desktop worked on Monday. On Tuesday you installed an OS update and changed a preference in a photo editor. On Wednesday you boot the previous Fedora Silverblue deployment. The editor still crashes on startup.

That result is useful evidence. The earlier operating system is running with much of the same user data. A broken preference can follow you across the boot menu.

## Name the three things that changed

On a Silverblue test machine inspect the booted deployment and the application packaging.

```bash
rpm-ostree status
flatpak list --app
findmnt -T "$HOME"
```

Check the marker for the booted deployment. A newly staged deployment can appear in the list before you've booted it. If the application is a Flatpak, record its installed version separately. Its update history can differ from the base system's.

Silverblue keeps mutable data under `/var`, with home directories normally under `/var/home`. A previous system deployment doesn't recreate yesterday's home directory. Be particularly careful with databases whose new version has already migrated its files.

## Change the profile without risking the original

Back up the application's settings and use a disposable user profile with a copy of a harmless photo. Launch the same application build under both accounts. If only the existing account fails, inspect per-user configuration, permissions and extensions. Check logs before assuming the preference is the culprit.

If both accounts fail on the newer deployment but work on the earlier one, compare drivers, runtime dependencies and any layered packages. Keep the application version and input image fixed while you test.

Before rolling a shared workstation fleet back, rehearse one machine with representative data. Open a file, save a copy and reopen it after reboot. A program that starts cleanly can still fail when it writes the first change.

Record which layer fixed the fault. The next update plan should tell people how to recover the application profile as clearly as it explains the boot menu.

[Fedora Silverblue](https://docs.fedoraproject.org/en-US/fedora-silverblue/) · [Silverblue updates and rollback](https://docs.fedoraproject.org/en-US/fedora-silverblue/updates-upgrades-rollbacks/)
