```yaml
id: wp-dec-design-before-code
kind: decision
timestamp: 2026-12-21T21:20:05Z
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;Lgm30jhBuyQualawFNcAVOzQfVAo07TSUwLCwEIL3DQ
  timestamp: 2026-12-21T21:20:05Z
  confidence: 0.9
createdAt: 2026-12-21T21:20:05Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: three tracks in one project; no code until one design is ready to become production-grade

Set by the project owner (2026-12-21). The project holds three tracks:

1. the original prototype, with its own design and architecture;
2. the on-chain privacy design, first version (`artifact-onchain-privacy-design`, Word version 1.15);
3. an alternative to track 2 (`investigation-ephemeral-deal-replication`).

The aim is to land on a design that becomes production-grade. Nothing is coded until the design is ready. How to move
forward then without breaking track 1 is to be worked out (`nw-constraint-original-prototype-not-broken`).

Effect on `goal-implementation-v2`, which plans the build of track 2: not stated by the owner.
