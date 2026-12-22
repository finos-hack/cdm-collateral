```yaml
id: nw-decision-omnibus-holding-ephemeral
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;UPQQkmUGZTMub1hUdaWcZpAr4SJnKy-9bIG2EtWnVO4
  timestamp: 2026-12-22T03:40:24Z
  confidence: 0.9
createdAt: 2026-12-22T03:40:24Z
updatedAt: 2026-12-22T03:40:24Z
```
# Decision: pledged tokens sit in the holder of record's omnibus account, as in the on-chain design

Chosen by the project owner (2026-12-21), because it agrees with design #2 (section 11.6 of
`artifact-onchain-privacy-design`). Members' tokens are held in one account per holder of record; pledges, returns
and enforcement between clients of the same holder are book entries made on final steps, and a token moves on its
ledger only between two holders' omnibus accounts. Part of the tokenization shared by both designs
(`nw-statement-tokenization-rosetta-shared`).
