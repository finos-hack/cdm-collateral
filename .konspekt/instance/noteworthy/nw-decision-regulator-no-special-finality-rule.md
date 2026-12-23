```yaml
id: nw-decision-regulator-no-special-finality-rule
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;ZUC_Nz4Z8-kH015jqz5A5ACpLzrXv148olumm1MdtV8
  timestamp: 2026-12-22T02:50:22Z
  confidence: 0.85
createdAt: 2026-12-22T02:50:22Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: the regulator has no special finality rule; it confirms hashes and receives deal data

Stated by the project owner (2026-12-21). Any k observers are enough for a step to be final; the maintainer's
suggested rule that the regulator acknowledge each day's steps before the next day's become final is dropped. The
owner considers it unlikely that a regulator would want to freeze a deal; confirming hashes and getting deal data is
enough.

Open: whether a regulator's rejection still stops a deal, as `nw-decision-observer-rejection-stops-deal` says for
every observer.
