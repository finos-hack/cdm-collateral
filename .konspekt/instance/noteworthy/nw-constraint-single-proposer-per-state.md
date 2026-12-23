```yaml
id: nw-constraint-single-proposer-per-state
kind: constraint
status: active
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;7fQB-2NQzQs39F7sWiLHRBHyJK8WHwcMt8n-pomEdsg
  timestamp: 2026-12-20T17:35:44Z
  confidence: 0.75
createdAt: 2026-12-20T17:35:44Z
updatedAt: 2026-12-23T18:06:06Z
```
# Constraint: in every deal state, the spec names exactly one party that may propose the next step

Stated by the project owner (2026-12-19): the contract logic says who can do what and when, so two parties cannot
propose the same step at the same time. The spec must therefore name one allowed proposer, or a fixed precedence, for
every state. Example: once a margin call is issued, only the receiving party may respond; a substitution request waits
until the call settles. Whether this is checked automatically against the spec is open.
