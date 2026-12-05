```yaml
id: nw-decision-envelope-log-versioning
kind: decision
review: proposed
provenance:
  conversationId: onchain-data-protection
  sourceRef: ni:///sha-256;8e6jMC7shW5wExRq7tb66tZSe4fdfbY8nduFJVSg8ic
  timestamp: 2026-12-05T13:30:09Z
  confidence: 0.9
createdAt: 2026-12-05T13:30:09Z
updatedAt: 2026-12-05T13:30:09Z
```
# Decision: one envelope log per network; changed by a new contract, never upgraded in place

Agreed by the project owner (2026-12-05):

- One envelope log contract, one nullifier set, one logic registry and one reference data registry per network, at
  addresses named in the network configuration.
- A change deploys a new envelope log contract; the contract has no upgrade mechanism or administrator functions. New
  streams open on the new contract; existing streams finish on the old one or move by close-and-reopen. The nullifier
  set stays one instance across versions, with each version added to its insert list by rulebook decision.

Recorded in `docs/architecture/onchain-privacy.md` sections 8.6, 8.7 and 15.3.
