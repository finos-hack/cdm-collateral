```yaml
id: nw-decision-no-reply-retry-then-offline
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;RP2OPXLf-9gIZy_LniijzxRG_nKS8HydY9Yzx3Wid4E
  timestamp: 2026-12-22T02:52:14Z
  confidence: 0.8
createdAt: 2026-12-22T02:52:14Z
updatedAt: 2026-12-22T02:52:14Z
```
# Decision: no reply is not a rejection; the step is retried, then the deal goes offline

Stated by the project owner (2026-12-21): rejecting and not replying are different. When any party in a
hash-validating role times out, the step is retried a set number of times, or the sender waits, and then the deal goes
offline.

Open: whether one observer's silence takes the deal offline when enough other observers have acknowledged
(`nw-decision-finality-participants-and-k-of-m-observers` lets the step become final), and whether an offline deal
can resume.
