```yaml
id: nw-decision-observers-replay-logic
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;AWuV89B8rdM5ru5Msi3QGMBoo1JP9OHKAwjG3vCdW_E
  timestamp: 2026-12-20T18:26:07Z
  confidence: 0.85
createdAt: 2026-12-20T18:26:07Z
updatedAt: 2026-12-20T18:26:07Z
```
# Decision: observers are content observers that replay the deal logic

Stated by the project owner (2026-12-20), choosing between a record observer (hashes, signatures and timestamps only)
and a content observer: observers receive the step content and replay the logic under the spec, checking the state
commitment as a participant does. An observer therefore learns the full deal, and can detect a step that breaks the
spec, including a change of terms that is not an amendment.
