```yaml
id: nw-decision-party-storage
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;bxWFUXoUrw8aAOSmbEB9YdxPr7ugYm3TK7t3HYGzdS4
  timestamp: 2026-12-23T13:30:29Z
  confidence: 0.85
createdAt: 2026-12-23T13:30:29Z
updatedAt: 2026-12-23T13:30:29Z
```
# Decision: what each party stores and how it exports it; the storage technology is each party's choice

Agreed by the project owner (2026-12-23). Each party keeps, per deal: the current state and its salt; every signed
message in order (steps, acknowledgements, rejections, cancellation records); test results; and the Rosetta and Java
source the deal's hashes refer to. The store is append-only until the retention period ends, encrypted at rest with
the key in the party's HSM, and re-verified (hash chain and signatures) on start-up. The export format, used for
recovery and dispute resolution, is the signed DSSE envelopes in order. Backups are each party's own business; the
recovery rule (`nw-decision-recovery-from-n-minus-1`) is the fallback.
