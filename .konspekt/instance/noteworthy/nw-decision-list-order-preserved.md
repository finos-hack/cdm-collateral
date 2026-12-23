```yaml
id: nw-decision-list-order-preserved
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;vPBfWcQWU3ADUNK2pkikcExuQz_iSxKsFQF2hrNSHSI
  timestamp: 2026-12-23T02:40:58Z
  confidence: 0.8
createdAt: 2026-12-23T02:40:58Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: the order of every list is part of the data and is never changed

Proposed by the project owner (2026-12-22): mandate that the order of lists stays unchanged. Every list in deal state
and events keeps the order in which its items were created or received; no implementation, Rosetta function or
code-implemented Java function may reorder a list except through an explicit, deterministic Rosetta operation (for
example `sort`). Two states with the same items in a different order are different states. No list is sorted before
hashing.

Refines `nw-decision-list-order-from-reference`, stating its rule as a requirement on every implementation. The
determinism test remains the check: each step is run in two separate JVMs and the commitments compared; a violation
found in `cdmx` is fixed under the add-only rule, and one found in CDM's Java is reported to FINOS.
