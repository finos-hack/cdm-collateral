```yaml
id: nw-decision-late-rejection-keeps-final-step
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;eFMDNp2q2kbPZ_VzgRe6llTyAkTloPJ-LOynS_3IFPw
  timestamp: 2026-12-21T22:15:44Z
  confidence: 0.85
createdAt: 2026-12-21T22:15:44Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: a late rejection does not undo a final step; it stops the next one

Confirmed by the project owner (2026-12-21). When a rejection arrives after the window
(`nw-decision-rejection-window`), the final step stays the latest agreed snapshot
(`nw-decision-rejected-by-all-or-limbo`) and the deal stops from the next step.
