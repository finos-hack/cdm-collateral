```yaml
id: nw-decision-uniform-protocol-parameters
kind: decision
review: proposed
provenance:
  conversationId: onchain-data-protection
  sourceRef: ni:///sha-256;ujI0WW6GcF_hKChUc_iUUD9cALlipA2DvGO2DfRB2us
  timestamp: 2026-12-03T13:10:15Z
  confidence: 0.9
createdAt: 2026-12-03T13:10:15Z
updatedAt: 2026-12-03T13:10:15Z
```
# Decision: uniform protocol parameters; operating rules move to the network rulebook

Agreed by the project owner (2026-12-03):

- One network-wide acknowledgement deadline held by the contract; no per-stream or per-step-type value.
- One network-wide arbitrator key held by the contract.
- The deadline value, TimedOut handling, who the arbitrator is, the validator set and the logic build upgrade
  procedure are network rulebook items, outside the privacy design.

Recorded in `docs/architecture/onchain-privacy.md` sections 7, 10.1 and 14.3.
