```yaml
id: nw-decision-finality-all-to-all-commitments
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;7fQB-2NQzQs39F7sWiLHRBHyJK8WHwcMt8n-pomEdsg
  timestamp: 2026-12-20T17:35:44Z
  confidence: 0.8
createdAt: 2026-12-20T17:35:44Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: a step is final when every party holds every party's identical signed commitment

Agreed with the project owner (2026-12-19). Equivocation (the proposer sending different valid events to different
parties) is caught by comparing hashes, provided the comparison is all-to-all: a step is final only once each party
holds the signed commitments of all parties for that step and they are identical. Cost: one extra round of messages per
step.
