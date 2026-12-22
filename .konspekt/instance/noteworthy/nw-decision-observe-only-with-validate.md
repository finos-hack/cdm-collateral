```yaml
id: nw-decision-observe-only-with-validate
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;UPQQkmUGZTMub1hUdaWcZpAr4SJnKy-9bIG2EtWnVO4
  timestamp: 2026-12-22T03:40:24Z
  confidence: 0.9
createdAt: 2026-12-22T03:40:24Z
updatedAt: 2026-12-22T03:40:24Z
```
# Decision: no party observes a deal without validating it

Stated by the project owner (2026-12-21). A party with access to a deal's data also validates it; there is no
read-only party such as an auditor. Access to data and validation therefore go together (`concept-deal-functions`).
