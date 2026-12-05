```yaml
id: nw-decision-accept-distinguishable-steps
kind: decision
review: proposed
provenance:
  conversationId: onchain-data-protection
  sourceRef: ni:///sha-256;JoXQio1IWGPY2-3z8kp3uUTJtRUR2y8S_4CEhURABw4
  timestamp: 2026-12-05T20:41:29Z
  confidence: 0.9
createdAt: 2026-12-05T20:41:29Z
updatedAt: 2026-12-05T20:41:29Z
```
# Decision: the design accepts that protocol events are distinguishable

Agreed by the project owner (2026-12-05): outsiders can tell pledge, rejection, timeout, ruling and member-change steps
apart on an unnamed stream; the design accepts this. Hiding rejections and timeouts would move finality and deadlines
off-chain; a dummy proof on every step to hide pledges stays available if phase 1 shows that visible pledges link
streams to firms. R13 is met for business credit events. Supersedes the open design challenge.

Recorded in `docs/architecture/onchain-privacy.md` sections 2.2, 2.3, 12 and 12.1.
