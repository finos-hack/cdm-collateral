```yaml
id: nw-decision-ephemeral-deal-replication
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;7fQB-2NQzQs39F7sWiLHRBHyJK8WHwcMt8n-pomEdsg
  timestamp: 2026-12-20T17:35:44Z
  confidence: 0.75
createdAt: 2026-12-20T17:35:44Z
updatedAt: 2026-12-20T17:35:44Z
```
# Decision: deal privacy by off-chain replication among the deal's parties

Proposed by the project owner (2026-12-19), with tokenization set aside:

- Deal privacy and the privacy of tokenized assets are treated as separate questions. This design covers the deal.
- No blockchain for the deal. "Ephemeral" means there is no online, shared view of a deal; the runtime can be started
  for a step and stopped. Each party keeps the deal state and the chain of signed steps in its own durable storage.
- The proposer sends each step (deal ID, sequence number, hash of the previous state, spec hash, CDM event, salted
  state commitment, signature). Every other party (Bank B and the regulator in the example) replays the step locally,
  recomputes the commitment, and signs it if it matches.
- Key rotation is part of the design: session keys per session; rotation of a signing key is itself a signed step.
