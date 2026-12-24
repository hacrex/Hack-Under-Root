---
id: hur-2021-kubernetes-image-drift
status: draft
archive_year: 2021
category: Kubernetes
labels:
- Kubernetes
- Container images
- DevSecOps
description: Follow a reused image tag through a two-node deployment. Compare the scan report with the running containers and close the gap before a rollout.
---

# Your scanner passed the image. Which build is Kubernetes running?

Two customers open the same page. One sees the new version. The other still gets yesterday's error. The deployment file says `billing:1.8`, the registry says `billing:1.8` and the security report has a green tick beside `billing:1.8`.

Ask for the image identity recorded in the report. A tag can move between the scan and the deployment.

## How a single tag turns into two builds

At 09:00 the team pushes build A under `1.8`. A scanner checks it, and a Pod starts on node East. At noon someone rebuilds the same source with a newer base image and pushes build B under the same tag.

Nothing in the Deployment template has changed. East can keep running A. A replacement Pod on West needs to pull the image for the first time and gets B. If East starts another Pod with `imagePullPolicy: IfNotPresent`, it may use its cached A again.

Switching to `Always` makes the runtime consult the registry on subsequent starts. It won't restart existing containers or recover the identity the scanner saw at 09:00.

## Ask each running Pod

On a cluster you administer, adapt this read-only example to your namespace and labels. It prints container names as well as image IDs so a sidecar doesn't get mistaken for the application.

```bash
kubectl -n shop get pods -l app=billing \
  -o custom-columns='POD:.metadata.name,NODE:.spec.nodeName'
kubectl -n shop get pods -l app=billing \
  -o jsonpath='{range .items[*]}{.metadata.name}{"\n"}{range .status.containerStatuses[*]}{.name}{" "}{.imageID}{"\n"}{end}{end}'
```

Different IDs deserve investigation. Before concluding there are two releases, check the node architectures and the runtime's identifier format. A multi-platform image can point to a different manifest for each architecture. Follow those references in the registry and compare like with like.

## Make the approval travel with the build

For a single-platform release, record the registry manifest digest at build time. Scan that exact image, keep the result with the digest and use the reviewed digest in the deployment. Keep a readable release name for support. A digest identifies the content. Keep the scanner results and the reviewer’s decision alongside it so the identity also has a history.

For the noon rebuild, ask for its own scan and rollout. When an incident lands tomorrow, the team can answer which machines ran B without guessing what `1.8` meant at lunchtime.

[Kubernetes 1.21 image pull behaviour](https://raw.githubusercontent.com/kubernetes/website/release-1.21/content/en/docs/concepts/containers/images.md) · [Docker image digests](https://docs.docker.com/reference/cli/docker/image/pull/)
