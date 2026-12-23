```yaml
id: nw-decision-oracle-key-in-opening-state
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;45DiYHc3W4FFEvfJEa-im1bBGcoOkHpD6j2jYKD75i4
  timestamp: 2026-12-23T18:03:52Z
  confidence: 0.85
createdAt: 2026-12-23T18:03:52Z
updatedAt: 2026-12-23T18:03:52Z
```
# Decision: an oracle's key is listed in the opening state and validators check its signature on every input

Agreed by the project owner (2026-12-23). The oracle (`nw-decision-oracle-not-observer`) signs each price or other
input it supplies; its public key is listed in the deal's opening state, and every validator checks the signature on
each oracle input a step uses. Changing the oracle or its key is an amendment under the agreement rule.
