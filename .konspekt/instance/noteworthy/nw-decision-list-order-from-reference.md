```yaml
id: nw-decision-list-order-from-reference
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;tj-49ibDjglo8VJrSQqUfK2Ym_WyA8nnJyz30v-CMg0
  timestamp: 2026-12-21T03:16:29Z
  confidence: 0.85
createdAt: 2026-12-21T03:16:29Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: list order in deal state is the order the reference code produces; no sorting

Chosen by the project owner (2026-12-20). CDM lists are serialized in the order the pinned reference jars produce them;
no list is sorted before RFC 8785 canonicalization. An independent implementation must reproduce that order. A
determinism test runs each step twice in separate JVMs and compares the state commitments, to catch order that depends
on incidental factors such as hash-set iteration. Replaces the sorting rule in `nw-decision-cdm-json-canonical-rules`.
