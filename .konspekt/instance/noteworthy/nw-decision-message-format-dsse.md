```yaml
id: nw-decision-message-format-dsse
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
# Decision: every message is a DSSE envelope signed with P-256, with canonical CDM JSON inside

Agreed by the project owner (2026-12-23). Steps, acknowledgements, rejections, cancellation records and test results
all use one format: a DSSE envelope signed with the sender's P-256 key (`nw-decision-p256-signatures-key-exchange`),
carrying canonical CDM JSON (`nw-decision-cdm-json-canonical-rules`). It is the envelope already chosen for test
results (`nw-decision-test-result-mechanism-ctrf-intoto`).
