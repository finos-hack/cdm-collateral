```yaml
id: nw-decision-addressing-in-opening-state
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;0Rg5aPCA_IBgvgLmSswoST7lyzIVr26fKms824Jsosw
  timestamp: 2026-12-23T12:33:43Z
  confidence: 0.85
createdAt: 2026-12-23T12:33:43Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: endpoints and TLS certificates are exchanged offline at opening and listed in the opening state

Agreed by the project owner (2026-12-23). Each party's API endpoint and TLS certificate are exchanged offline when the
deal opens, together with the signing keys, and recorded in the deal's opening state. A change of endpoint,
certificate or signing key is an amendment under the agreement rule (`nw-constraint-agreement-rule-everywhere`).
