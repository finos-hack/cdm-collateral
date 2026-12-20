```yaml
id: nw-decision-r9-visible-flow-dropped
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;szchLLrFMO0djD2bNVsXXEDFL2Sk32RB5VNX2PX3L18
  timestamp: 2026-12-20T18:36:11Z
  confidence: 0.85
createdAt: 2026-12-20T18:36:11Z
updatedAt: 2026-12-20T18:36:11Z
```
# Decision: visible flow (R9) is not a requirement of the ephemeral design

Confirmed by the project owner (2026-12-20). Outsiders do not need to see that a deal is active or when its steps
happen. The record beyond the participants (R4) and the evidence beyond them (R10) are provided by observers
(`nw-decision-tamper-proof-against-participants`). R9 remains a requirement of the on-chain design (Word version 1.15).
