```yaml
id: nw-decision-regulator-observer-mandatory
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;xJNCrABXp3h8P0MgTTbMXJyoegTL3_v1--Ec-VrkTqA
  timestamp: 2026-12-20T18:51:04Z
  confidence: 0.85
createdAt: 2026-12-20T18:51:04Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: every deal has at least one regulator as an observer; a deal cannot opt out

Stated by the project owner (2026-12-20): a deal may not opt out of the regulator observer. Together with
`nw-decision-regulator-observer-default` ("at least one, by default"), at least one regulator is an observer of every
deal, and so sees the full deal (`nw-decision-observers-replay-logic`).
