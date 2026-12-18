# Software Supply Chain Security: From SBOMs to Verified Provenance

**Date:** 2025 (archive year; exact publication date not assigned)
**Category:** Cybersecurity & Hacking
**Status:** Draft — newly written archive contribution

---

A container image can contain hundreds of dependencies that never appear in an application's source tree. Supply chain security asks not only what is inside an artifact, but who built it and under what conditions.

## Inventory is the starting point

Generate a software bill of materials (SBOM) during the build using a tool such as Syft. Store the SBOM alongside the immutable image digest. Scan dependencies with a vulnerability scanner and prioritize findings by exposure, exploitability and available fixes rather than severity alone.

## Establish build identity

Use isolated CI runners and short-lived credentials. Pin build dependencies and base images where practical. Produce provenance describing the source revision and build process, and sign artifacts using a supported signing system such as Sigstore.

## Enforce at deployment

An admission policy can require trusted signatures and approved registries. Verify the expected signer identity and issuer, not merely the presence of a signature. Introduce enforcement in audit mode first, and document exceptions with owners and expiration dates.

## Respond to a vulnerable dependency

Search stored SBOMs for affected components, identify deployed image digests, rebuild with patched dependencies and roll out replacements. Preserve the old evidence for incident review. An SBOM is an inventory, not proof that an artifact is safe.

## References

- https://slsa.dev/
- https://docs.sigstore.dev/
- https://www.cisa.gov/sbom
