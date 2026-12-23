```yaml
id: nw-decision-recovery-mismatch-cancels-deal
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;xbbpvLAF756zgodza3dLGWbiPXvVbsLFRs-cQMmU5HA
  timestamp: 2026-12-23T03:43:48Z
  confidence: 0.8
createdAt: 2026-12-23T03:43:48Z
updatedAt: 2026-12-23T03:43:48Z
```
# Decision: if recovered copies do not match and the parties cannot fix it, the deal is cancelled and goes to offline dispute resolution

Stated by the project owner (2026-12-22). When a party recovers a lost copy (`nw-decision-recovery-from-n-minus-1`)
and the copies it receives do not match, the parties try to fix the mismatch. If they cannot, the deal moves into a
cancelled state, not limbo; the participants make a best effort to record the cancellation, and the matter goes to
dispute resolution outside the protocol. The maintainer's earlier reading (limbo) is not adopted.

Open: how the cancellation is recorded when the agreement rule cannot be met; how long the parties try before
cancelling; and whether a step on which validators disagree (`nw-decision-rejected-by-all-or-limbo`) should end the
same way.
