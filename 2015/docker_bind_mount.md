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

## Read the mount from the application's point of view

Picture the layout inside the image before startup.

```text
/opt/shop/
    app.py
    templates/
        checkout.html
    uploads/
```

On the host, the directory `/srv/orders` contains a customer receipt called invoice.pdf. You want that file available to the application. The two mount specifications below differ by a single directory name.

| Host path | Container path | What the program sees |
|---|---|---|
| /srv/orders | /opt/shop | invoice.pdf where app.py used to be |
| /srv/orders | /opt/shop/uploads | app.py in place and invoice.pdf inside uploads |

For the first mapping, opening `/opt/shop/app.py` takes the lookup into the mounted directory. Linux looks there for app.py. It doesn't combine the two directory listings or fall through to the lower one when the name is absent.

That also explains a more confusing failure. A developer mounts an old checkout containing its own app.py at /opt/shop. The process starts without a complaint, then serves last month's code from a brand new image. Check a recognisable line in the file the running process can actually see before spending an afternoon investigating stale images.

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

### What if both containers fail?

The comparison depends on a known starting point. If the first command fails, the second one tells you very little about mounts. Check the image name and its contents first.

If the file appears in both places yet the application gets Permission denied, you have another question. The mount makes a host file visible, but the process still needs permission to open it. Compare the numeric owner and group of the host file with the identity of the application process. A successful listing as the administrator can hide a problem that the ordinary application account hits every time.

If reading works and saving fails, check whether the mount carries the `ro` suffix. A read-only mount is an excellent fit for templates. It would make a rather frustrating home for customer uploads.

## Give the uploads their own address

For the shop, map a prepared host directory to `/opt/shop/uploads`. That leaves `/opt/shop/app.py` visible. Check that the application's user can write to the upload directory, then save a test upload and look for it on the host.

One wrinkle if you use a remote daemon or a Docker Machine VM. The host path has to exist where the daemon runs. Your terminal can expand `$PWD` into a perfectly reasonable path that means something else on the other machine.

[Docker 1.9.1 host directory mounts](https://github.com/moby/moby/blob/v1.9.1/docs/userguide/dockervolumes.md#L89)
