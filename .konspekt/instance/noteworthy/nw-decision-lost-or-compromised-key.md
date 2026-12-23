```yaml
id: nw-decision-lost-or-compromised-key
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
# Decision: a lost or compromised signing key is replaced after an offline handshake, by an amendment of the other parties

Agreed by the project owner (2026-12-23). The owner of the key repeats the offline handshake with the other parties,
as at opening, to prove its identity and give its new key. The other transacting parties and at least one extra
validator record the new key in an amendment. Any step signed with the old key after the reported time of compromise
is rejected.
