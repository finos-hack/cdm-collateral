```yaml
id: nw-decision-spec-hash-manifest
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;VUOcP6yDiq8LHKfwPRyVqM_JuCDWmrQ-7mLGVIeSf6w
  timestamp: 2026-12-20T18:46:56Z
  confidence: 0.8
createdAt: 2026-12-20T18:46:56Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: the spec hash is the hash of a manifest of the spec files' hashes

Confirmed by the project owner (2026-12-20). The spec (the CDM release's `.rosetta` sources for the namespaces the
deal uses, the serialization rules, and the conformance reference) is hashed as published, with no canonicalization:
a manifest lists each file's path and the SHA-256 of its raw bytes, sorted by path, and the spec hash is the SHA-256
of the manifest. Files are taken as UTF-8 with LF line endings.

Note required by the owner: post-quantum readiness. To be designed in: the manifest and every commitment name their
hash algorithm, so the algorithm can be changed for new deals; the signature and key-exchange algorithms are open.
