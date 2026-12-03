```yaml
id: nw-decision-asset-level-contracts
kind: decision
review: proposed
provenance:
  conversationId: onchain-data-protection
  sourceRef: ni:///sha-256;RQnCAszUkzSeYrNzEawF3a1vRnYuxTU6e-KQwTK0p7o
  timestamp: 2026-12-03T02:53:40Z
  confidence: 0.9
createdAt: 2026-12-03T02:53:40Z
updatedAt: 2026-12-03T02:53:40Z
```
# Decision: omnibus holding, provenance anchors unchanged, record keeper confirms in the stream

Agreed by the project owner (2026-12-02) on the proposal in `nw-proposal-asset-level-contracts`:

- `TokenizedCollateral`: tokens sit in omnibus accounts of the holder of record; client ownership and encumbrance
  are the holder's books, committed daily; only holder-to-holder movements are on-chain. `CollateralControl` stops
  holding tokens; its rules become replayed deal logic.
- `ProvenanceAnchors`: unchanged.
- `RecordKeeperRegister`: retired; the record keeper confirms by an envelope in the deal stream.
- Initial margin segregation in the holder's books is a legal question for production; the prototype goes ahead on
  book segregation.

Recorded in `docs/architecture/onchain-privacy.md` section 9.6 and section 12.
