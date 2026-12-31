---
id: hur-2025-software-supply-chain-security-sbom-provenance
status: draft
category: Cybersecurity & Hacking
archive_year: 2025
labels:
- Supply Chain
- Containers
- DevSecOps
description: Match an SBOM and build provenance to a running container, including the platform-specific image behind a multi-architecture tag.
---

# The SBOM says the package is fixed. Which image did Kubernetes start?

The build team sends a clean software bill of materials for `reports:stable`. The cluster inventory still shows an old library. Both teams can be reading the right report for different images.

A tag gives you a convenient name. To reconcile the reports, follow the content identifier from the running container back through the build.

## Begin with the running copy

With read access to a lab namespace, inspect the Pod rather than relying only on the Deployment template. Substitute the real Pod name.

```bash
kubectl -n lab get pod reports-demo -o json |
  jq -r '.status.containerStatuses[] |
         [.name, .image, .imageID] | @tsv'
```

Match the container name first. A sidecar can carry a second copy of the same library. Include init containers in a full inventory. Inspect each replica during a rolling update because the old and new builds can coexist.

The runtime's image ID format varies. Determine what it identifies before comparing it with a registry digest. A multi-platform tag can reference an index whose entries point to separate Linux images for amd64 and arm64. A report for the amd64 build might say very little about the arm64 node that raised the finding.

## Ask three questions of the build records

Which artifact did the SBOM describe? Match its subject to the relevant platform image or establish how a combined report covers that image.

Who built it and from which source revision? Verify the provenance through the project's established verification tooling against the approved builder identity, source repository and release policy. A valid signature from an unrelated build job shouldn't satisfy that policy.

What happens when the evidence is missing? Try a disposable deployment with the expected attestation and another with a mismatched subject. The policy should distinguish the two and explain the refusal.

After rebuilding, check the running identifiers again, including scheduled jobs and rollback manifests. Keep the earlier report attached to its original image. If the next alert points at yesterday's digest, you can tell whether the fix failed or an old job just ran again.

[SLSA](https://slsa.dev/) · [Sigstore](https://docs.sigstore.dev/) · [CISA on SBOMs](https://www.cisa.gov/sbom)
