```yaml
id: nw-decision-hash-the-spec
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;7fQB-2NQzQs39F7sWiLHRBHyJK8WHwcMt8n-pomEdsg
  timestamp: 2026-12-20T17:35:44Z
  confidence: 0.8
createdAt: 2026-12-20T17:35:44Z
updatedAt: 2026-12-20T17:35:44Z
```
# Decision: the parties hash the spec, not an executable

Stated by the project owner (2026-12-19): the parties use a common standard for the data model and the logic
representation, and that standard is what is hashed ("hash the spec"). Each party may run its own implementation.
Consequences recorded in the conversation: the spec hash covers the CDM release, the Rosetta function definitions
used, a canonical serialization of deal state, and a conformance reference; disagreements between implementations need
a reference to settle them (open).
