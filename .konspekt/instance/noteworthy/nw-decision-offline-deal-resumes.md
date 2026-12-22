```yaml
id: nw-decision-offline-deal-resumes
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
# Decision: an offline deal resumes from the latest agreed snapshot when the missing reply arrives

Confirmed by the project owner (2026-12-21). A deal that went offline because a required validator did not reply
(`nw-decision-no-reply-retry-then-offline`) continues from the latest agreed snapshot once the reply arrives.
