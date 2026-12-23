```yaml
id: nw-decision-observer-rejection-stops-deal
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;kO_-_akJrFFMmhmlEUM32ErfA5mX5hUqvgyly0CZy2g
  timestamp: 2026-12-20T18:32:02Z
  confidence: 0.75
createdAt: 2026-12-20T18:32:02Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: a step that breaks the spec stops the deal, by observer rejection

Stated by the project owner (2026-12-20): the deal has to stop if the spec is broken, and an observer rejecting the
step is the easiest way to achieve it. An observer whose replay does not match, or finds a spec violation, signs a
rejection of the step instead of an acknowledgement. Open in the conversation: whether one rejection stops the deal
even when k other observers acknowledged it, and what happens after the deal stops.
