```yaml
id: nw-assumption-prototype-full-visibility
kind: assumption
status: validated
review: proposed
provenance:
  conversationId: onchain-data-protection
  sourceRef: ni:///sha-256;X-g-NMWOTZhXnJxyNlxbQNlLPjH5h4t887kEpv7_CAM
  timestamp: 2026-12-03T13:13:36Z
  confidence: 0.85
createdAt: 2026-12-03T13:13:36Z
updatedAt: 2026-12-03T13:13:36Z
```
# Assumption: every participant sees all on-chain deal data in the current prototype

Every Besu node in the prototype holds all contract state, so every participant reads the data of every contract in
the leak inventory of `docs/architecture/onchain-privacy.md` section 1: margin calls, pledges and transfers in
`CollateralControl`, CCP margin statements and default waterfalls, repo and securities-loan parties and close-outs,
triparty terms, reconciliation break counts, the oracle's public default flag, and every token balance and transfer.

Validated: read from `contracts/contracts/*.sol` (Observed). Acceptable while the prototype uses test data only
(`nw-prototype-scope`). Holds for each flow until that flow moves to encrypted streams: one margin call flow in
phase 1, the remaining flows by phase 4 (`nw-decision-prototype-builds-all-phases`).

Supersedes `nw-assumption-besu-visibility` (owner, 2026-12-03), which covered margin data only.
