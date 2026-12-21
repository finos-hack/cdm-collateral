```yaml
id: nw-constraint-original-prototype-not-broken
kind: constraint
status: active
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;Lgm30jhBuyQualawFNcAVOzQfVAo07TSUwLCwEIL3DQ
  timestamp: 2026-12-21T21:20:05Z
  confidence: 0.9
createdAt: 2026-12-21T21:20:05Z
updatedAt: 2026-12-21T21:20:05Z
```
# Constraint: building the production-grade design must not break the original prototype

Stated by the project owner (2026-12-21). Applies to whichever of the on-chain privacy design and its alternative is
built. Observed in the repository on the same date: phase 4 of `docs/plans/implementation-v2.md` retires the original
prototype's fully visible path, which conflicts with this constraint; `services/collateral` depends on `cdm-ext`, so a
change to `cdm-ext` reaches the original prototype.
