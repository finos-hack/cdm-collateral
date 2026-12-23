```yaml
id: nw-decision-spec-manifest-contents
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;TLcxBPJTnb4BlFEfNrjkG-ZhjCnheS-THaw7LnJoP4E
  timestamp: 2026-12-21T03:12:01Z
  confidence: 0.85
createdAt: 2026-12-21T03:12:01Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: the spec manifest lists the Rosetta sources, the generator version and the built jars; the jars are authoritative

Confirmed by the project owner (2026-12-20). Refines `nw-decision-spec-hash-manifest`: the manifest lists the
`.rosetta` sources, the code generator version, and the SHA-256 of the built jars. Where source and jars disagree, the
jars decide, since they are what runs.
