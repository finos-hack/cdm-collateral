```yaml
id: nw-decision-recovery-from-n-minus-1
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;QucwmrxaaDQS_YFbapNkZrttWwTUXOd7evgBIvLEvco
  timestamp: 2026-12-22T13:16:43Z
  confidence: 0.85
createdAt: 2026-12-22T13:16:43Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: a lost copy is recovered from all N-1 other transacting parties, plus an extra validator when N = 2

Stated by the project owner (2026-12-22). A party that lost its copy of a deal recovers it from the other N-1
transacting parties, N being the number of transacting parties in the deal. When N = 2, that is the other party and
at least one extra validator. Recovery from fewer sources could let a bad deal history be injected.

Maintainer's reading, to be confirmed: the copies must be identical up to the latest final step; if they differ, the
deal is treated as in limbo (`nw-decision-rejected-by-all-or-limbo`).
