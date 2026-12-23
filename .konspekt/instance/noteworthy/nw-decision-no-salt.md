```yaml
id: nw-decision-no-salt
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
# Decision: state commitments in design #3 are not salted

Stated by the project owner (2026-12-23): drop the salt from design #3. In design #2 commitments sit on a shared chain
and are salted so outsiders cannot guess low-entropy content; in design #3 hashes travel only between parties who see
the full deal, so a salt protects nothing. The state commitment is the hash of the canonical state; no salt is stored,
sent at recovery or handed to a joining party.
