```yaml
id: nw-decision-window-and-retries-per-deal
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;8jfRuRe_-wV0KM8ruGL3hm5aIstAA888CAvOrDm040k
  timestamp: 2026-12-22T17:09:34Z
  confidence: 0.85
createdAt: 2026-12-22T17:09:34Z
updatedAt: 2026-12-23T18:03:52Z
```
# Decision: the rejection window and the retries are set per deal at opening; the window ends early when all have answered

Accepted by the project owner (2026-12-22), as suggested by the maintainer. The rejection window
(`nw-decision-rejection-window`) and the number of retries and wait before a deal goes offline
(`nw-decision-no-reply-retry-then-offline`) are agreed per deal at opening, so intraday deals can use shorter values.
The window ends early once every validator has answered. Default for the window: 10 minutes (owner, 2026-12-23), until replay time
is measured. Both must fit within the shortest business deadline of the deal.
