```yaml
id: nw-statement-ephemeral-vs-v1-15
kind: statement
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;7fQB-2NQzQs39F7sWiLHRBHyJK8WHwcMt8n-pomEdsg
  timestamp: 2026-12-20T17:35:44Z
  confidence: 0.65
createdAt: 2026-12-20T17:35:44Z
updatedAt: 2026-12-20T17:35:44Z
```
# Statement (maintainer): ephemeral replication compared with Word version 1.15 of the on-chain design

Maintainer's assessment, 2026-12-20, in answer to the project owner.

- Easier to implement: it removes the shared QBFT network, submission nodes, header and body keys with HSM-derived
  epoch keys, body-key escrow, envelope padding, and (with tokenized assets) the encumbrance circuit and nullifier set.
- More robust on: no permanent ciphertext, no flow metadata, fewer key types, less exposure to FMU designation.
- Less robust on: liveness (every step needs the third replica online), no neutral record of order and time,
  evidence beyond the parties held by one copy, recovery from counterparties, the regulator seeing the full deal, and
  disagreement between independent implementations of the spec.
- Part of the simplification comes from giving up R4, R9 and R10; whether those remain requirements is open. The
  weak points come from the regulator being the third replica; a neutral utility or notary as the third replica, with
  the regulator as an observer, is suggested.
