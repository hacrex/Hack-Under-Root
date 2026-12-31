---
id: hur-2026-homelab-virtualization-backup
status: draft
category: Virtualization
archive_year: 2026
labels:
- Homelab
- Proxmox
- Backups
description: Trace a photo library across a guest disk, a bind mount and network storage before counting a successful boot as a recovery.
---

# Your Proxmox guest booted from backup. Did the family photos come back?

The photo server boots on a spare machine. Its web page shows every album cover. Open a picture at full resolution and the browser returns a missing file.

An application can keep its database and thumbnails on the system disk while the originals live on a separate filesystem. A backup of the first disk makes a remarkably convincing demonstration until somebody clicks Download.

## Find one original before making the backup

Choose a harmless test photograph with a recognisable filename. Inside the Linux guest, inspect the filesystem behind the actual originals directory.

```bash
findmnt -T /srv/photos/originals
df -h /srv/photos/originals
```

Compare that source with the guest configuration and backup job on the Proxmox host. For a VM, check which virtual disks participate in backup. For a container, distinguish storage-backed mount points from host bind mounts. In particular, don't count on a container backup to include the files behind a host bind mount. A network share needs its own protection too.

Write the physical storage location beside each component. A second virtual disk on the same failed drive is a poor recovery destination.

## Make the spare prove it can stand alone

Restore under a separate guest ID on an isolated network with enough space. Prevent the rehearsal from mounting the live family share. Otherwise a successful download can quietly come from the original server.

Restore the separate data copy if the design needs it. Check that the application account can read the full-resolution file, then compare it with the test original. Import one extra disposable picture and confirm that it lands on the restored storage. A missing mount can redirect fresh writes onto the small system disk.

Repeat after rebooting the spare. If the albums disappear, check mount order and credentials before changing the photo application. Keep network settings, storage mappings and the recovery steps somewhere you can reach while the main host is off.

[Proxmox VE](https://pve.proxmox.com/pve-docs/) · [Backup and restore](https://pve.proxmox.com/pve-docs/chapter-vzdump.html)
