```yaml
id: nw-decision-rosetta-deal-logic
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;R6cUyDEf9ROn4G2E2LYAOgvqYka91MskKA3WvTY6_FE
  timestamp: 2026-12-21T21:08:05Z
  confidence: 0.85
createdAt: 2026-12-21T21:08:05Z
updatedAt: 2026-12-21T21:08:05Z
```
# Decision: deal logic is written in Rosetta, replacing Solidity

Stated by the project owner (2026-12-21): "we're moving from SOL to Rosetta". In the ephemeral design all deal logic,
including who may act in each state and when, is written in Rosetta (`.rosetta` sources), as the `cdmx` extension
already is (`wp-adr-cdm-extension-rune`). `NextMarginCallStep` returns the next step but not the party allowed to take
it; that rule is still to be written. Whether the on-chain design (`nw-decision-private-evm-per-deal`, Solidity in a
private EVM) also moves was not stated.
