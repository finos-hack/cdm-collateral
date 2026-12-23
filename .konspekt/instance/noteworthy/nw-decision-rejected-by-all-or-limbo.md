```yaml
id: nw-decision-rejected-by-all-or-limbo
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;my11-skworzxkB8vDZcG7xv7q9-Lgr07WPmjwk5riVQ
  timestamp: 2026-12-21T22:10:13Z
  confidence: 0.8
createdAt: 2026-12-21T22:10:13Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: a rejection is shared by all, or the deal stays in limbo; everyone keeps the latest agreed snapshot

Stated by the project owner (2026-12-21): a rejected deal is either rejected by all or goes into a limbo state
forever, and everyone keeps its latest agreed snapshot. The protocol has no ruling, arbitrator or timeout to end the
limbo, since a regulator could not be expected to force a bad actor back into the protocol
(`nw-decision-bad-faith-outside-design`).

Confirmed by the owner on 2026-12-22 (source `ni:///sha-256;q7FFMHX9yxwe4KXDpbL-cBuMgBQR4RhSgGJrCH7y54Y`): when all reject a step, only that step is discarded and the
deal continues from the latest agreed snapshot. When they disagree, the deal stays in limbo. What counts as the snapshot after a late rejection
(`nw-decision-rejection-window`) is open.
