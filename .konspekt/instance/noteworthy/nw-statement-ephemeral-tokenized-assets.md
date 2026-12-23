```yaml
id: nw-statement-ephemeral-tokenized-assets
kind: statement
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;7fQB-2NQzQs39F7sWiLHRBHyJK8WHwcMt8n-pomEdsg
  timestamp: 2026-12-20T17:35:44Z
  confidence: 0.6
createdAt: 2026-12-20T17:35:44Z
updatedAt: 2026-12-23T18:06:06Z
```
# Statement (maintainer): ephemeral deal replication can be combined with tokenized assets

Maintainer's answer to the project owner's question of 2026-12-20; not decided.

- The deal stays off-chain among the replicas; assets are tokens on a ledger run by the holder of record.
- A collateral movement is two deal steps: the settlement instruction agreed (step n), then settled or failed
  (step n+1), recording the holder's signed confirmation or the ledger transaction hash.
- The state commitment is a Merkle root over the state hash and the instruction hash, so the holder can check an
  instruction against the signed root without seeing the rest of the deal. The holder acts only on an instruction
  carrying the full signature set.
- A pledge locks or moves the token, so the ledger's double-spend check enforces single encumbrance; no nullifier set.
- Token movements remain visible on the asset ledger unless members hold through omnibus accounts at the holder of
  record (preferred) or tokens are confidential.
