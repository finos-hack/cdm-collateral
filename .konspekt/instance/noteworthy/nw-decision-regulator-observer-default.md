```yaml
id: nw-decision-regulator-observer-default
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;szchLLrFMO0djD2bNVsXXEDFL2Sk32RB5VNX2PX3L18
  timestamp: 2026-12-20T18:36:11Z
  confidence: 0.75
createdAt: 2026-12-20T18:36:11Z
updatedAt: 2026-12-20T18:36:11Z
```
# Decision: by default, at least one regulator is an observer of each deal

Stated by the project owner (2026-12-20): "at least one, by default". A regulator that is an observer replays the deal
and so sees its full content (`nw-decision-observers-replay-logic`). Not stated: whether a deal may opt out of the
default.
