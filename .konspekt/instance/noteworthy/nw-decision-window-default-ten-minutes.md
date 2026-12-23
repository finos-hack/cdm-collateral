```yaml
id: nw-decision-window-default-ten-minutes
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;45DiYHc3W4FFEvfJEa-im1bBGcoOkHpD6j2jYKD75i4
  timestamp: 2026-12-23T18:03:52Z
  confidence: 0.85
createdAt: 2026-12-23T18:03:52Z
updatedAt: 2026-12-23T18:03:52Z
```
# Decision: the rejection window is configurable per deal, with a default of 10 minutes; timing figures are still needed

Stated by the project owner (2026-12-23), for scale and timeliness (R8, R12): make it configurable per deal, 10 minutes
by default. Updates `nw-decision-window-and-retries-per-deal`. Measured replay and signing times are still needed to
check the default against same-day and intraday deadlines. Substitution across two holders stays open.
