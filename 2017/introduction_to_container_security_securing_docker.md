---
id: hur-2017-container-writes
status: draft
archive_year: 2017
category: Docker
labels:
- Docker
- Kubernetes
- Container security
description: Find the directories a service writes to, give temporary files a small workspace and check what survives a container restart or a replacement Pod.
---

# A read-only container still needs somewhere to write

The application starts, serves its welcome page and passes the health check. The first customer who asks for a PDF gets an error. Somewhere in the logs there's a line about a read-only filesystem.

Turning off the restriction will probably get the PDF out. It will also leave you guessing which directory the program needed. Find that path first. For a report generator it may be as small as a temporary folder used for a few seconds.

## Give every write a lifetime

Suppose a small service reads templates from its image, builds pages in /work and stores the finished invoice in a document service. The template should stay exactly as it was shipped. The page fragments are disposable. The final invoice has to survive even if the machine disappears tonight.

A read-only root filesystem makes that distinction visible. Ordinary writes into the image's filesystem fail. A separate volume mounted at /work can still be writable. A program with permission to write there can fill it, so the size and contents of that workspace still matter.

## Try one harmless write on Docker

This is a lab exercise for a Linux Docker host you administer, using a trusted local BusyBox image tagged 1.27. Use a disposable environment. No network access or host folder is needed for the running container.

```bash
docker run --rm --network none --read-only \
  --tmpfs /work:rw,noexec,nosuid,size=16m \
  busybox:1.27 sh -c '
    if touch /probe; then echo "Unexpected root write"; exit 1; fi
    echo draft > /work/page && cat /work/page
  '
```

Expect an error mentioning the read-only filesystem for /probe, followed by `draft`. Read that first error carefully. A permission error for an unprivileged user can also prevent the write on a perfectly writable filesystem. The two failures describe different controls.

The 16 MiB mount is for the exercise. If each simultaneous report needs 6 MiB of temporary space, two might fit. Three need at least 18 MiB. A failure only at lunchtime could be a capacity problem even when the permissions are right.

## What changes in Kubernetes?

In a Pod specification the container's security context can set `readOnlyRootFilesystem` to true. Give it a volume mount at /work backed by an `emptyDir` volume in the Pod. The directory starts empty for that Pod. A replacement container in the same Pod can find files the previous process left behind.

That detail is easy to miss if you tried the Docker example first. A Docker tmpfs mount goes away when its container stops. Kubernetes gives emptyDir the lifetime of the Pod. A replacement Pod gets a fresh directory.

Ask the developer what happens if the generator stops after writing half a page. A retry should create a fresh work file and publish the completed document only after the job succeeds. Test an interrupted job on a disposable deployment, then replace the Pod and fetch an already completed invoice.

I'd put that last check alongside the welcome page test. A healthy server that has lost yesterday's invoices is going to make for a very long morning.

[Docker 17.05 runtime options](https://github.com/moby/moby/blob/v17.05.0-ce/docs/reference/run.md#tmpfs-mount-tmpfs-filesystems) · [Kubernetes 1.7 container settings](https://github.com/kubernetes/kubernetes/blob/v1.7.0/pkg/api/v1/types.go#L4526) · [Kubernetes emptyDir lifetime](https://kubernetes.io/docs/concepts/storage/volumes/#emptydir)
