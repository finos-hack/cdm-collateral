```yaml
id: nw-decision-observer-ack-time-trusted
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;szchLLrFMO0djD2bNVsXXEDFL2Sk32RB5VNX2PX3L18
  timestamp: 2026-12-20T18:36:11Z
  confidence: 0.85
createdAt: 2026-12-20T18:36:11Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: each observer's signed acknowledgement time is the trusted time of a step

Confirmed by the project owner (2026-12-20). Disputes about when a step was made or answered, for example against a
margin-call deadline, use the times in the observers' signed acknowledgements.
