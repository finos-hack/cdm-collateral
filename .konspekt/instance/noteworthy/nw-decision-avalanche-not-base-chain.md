```yaml
id: nw-decision-avalanche-not-base-chain
kind: decision
review: proposed
provenance:
  conversationId: onchain-data-protection
  sourceRef: ni:///sha-256;GFfeF_M2wXnZ_mizRbpxEwxPCSY96Z5HqQMT8qLDAug
  timestamp: 2026-12-07T12:51:01Z
  confidence: 0.9
createdAt: 2026-12-07T12:51:01Z
updatedAt: 2026-12-07T12:51:01Z
```
# Decision: Avalanche L1s recorded as design options; the shared network stays on Besu

Agreed by the project owner (2026-12-07): the design document describes Avalanche L1s with pros and cons (one L1 per
deal; one permissioned L1 for the whole network; eERC tokens), and the fit matrix carries an Avalanche column. Avalanche
is not assessed further as an alternative base chain; the design stays on Besu, with an Avalanche L1 noted as a
compatible base chain.

Recorded in `docs/architecture/onchain-privacy.md` sections 3.1 and 3.8.
