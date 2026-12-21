---
id: hur-2015-docker-bind-mount
status: draft
archive_year: 2015
category: Cloud & DevSecOps
labels:
- Docker
- Storage
description: Compare two containers from one image to find out why a host directory can hide files already present in the image.
---

# Docker can find your application until you add -v

The image builds. The application starts. Then you add a volume for uploads and get `app.py: No such file or directory`.

Check the mount destination inside the container first. If the application lives in `/opt/shop` and you mount an empty host directory at `/opt/shop`, the empty directory is exactly what the process will see. The copy of app.py in the image is still there, underneath the mount.

Rebuilding the same Dockerfile can keep you busy for hours without moving that file an inch.

## Ask two containers the same question

Here's an illustrative Docker 1.9 check for a local Linux daemon. Use a new empty directory and a trusted BusyBox image already available locally under the name `busybox`. The first command checks that your particular image has the sample file.

```bash
mkdir empty
docker run --rm busybox ls /etc/passwd
docker run --rm -v "$PWD/empty:/etc:ro" busybox ls -A /etc
docker run --rm busybox ls /etc/passwd
```

Only the middle listing should be empty. Each command starts a fresh container. The first and last use the image's own directory. The middle one shows your empty directory in its place. The read-only flag keeps this demonstration from writing to the host folder.

Leave system directories alone in your actual application. The point of using /etc here is that you can recognise a missing file without first building a sample shop.

## Give the uploads their own address

For the shop, map a prepared host directory to `/opt/shop/uploads`. That leaves `/opt/shop/app.py` visible. Check that the application's user can write to the upload directory, then save a test upload and look for it on the host.

One wrinkle if you use a remote daemon or a Docker Machine VM. The host path has to exist where the daemon runs. Your terminal can expand `$PWD` into a perfectly reasonable path that means something else on the other machine.

[Docker 1.9.1 host directory mounts](https://github.com/moby/moby/blob/v1.9.1/docs/userguide/dockervolumes.md#L89)
