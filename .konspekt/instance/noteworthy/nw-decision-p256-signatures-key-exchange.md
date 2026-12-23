```yaml
id: nw-decision-p256-signatures-key-exchange
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;t8rAvz_j0l6pHtMp6jDTzJRvBv3bdRaSRhjP6JVU43w
  timestamp: 2026-12-23T01:01:35Z
  confidence: 0.85
createdAt: 2026-12-23T01:01:35Z
updatedAt: 2026-12-23T01:01:35Z
```
# Decision: ECDSA and ECDH on curve P-256, with deterministic signatures (RFC 6979); subject to change

Agreed by the project owner (2026-12-22), with the note that this is subject to change if and when required. Applies
`nw-decision-classical-crypto-pq-upgrade-later`: every signature and key names its algorithm, so a deal can move to
other algorithms, including ML-DSA and ML-KEM, by amendment. Reasons: P-256 is supported by practically all bank
hardware security modules, and the prototype already signs verifiable credentials with P-256 keys.
