```yaml
id: nw-decision-cdm-json-canonical-rules
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;VUOcP6yDiq8LHKfwPRyVqM_JuCDWmrQ-7mLGVIeSf6w
  timestamp: 2026-12-20T18:46:56Z
  confidence: 0.85
createdAt: 2026-12-20T18:46:56Z
updatedAt: 2026-12-20T18:46:56Z
```
# Decision: RFC 8785 applies to deal state and events, with fixed rules for the CDM JSON fed into it

Confirmed by the project owner (2026-12-20). RFC 8785 is used for deal state and CDM events only; the logic is hashed
as files (`nw-decision-spec-hash-manifest`). Before canonicalization:

- decimals (amounts, quantities, rates) are JSON strings, with no exponent and no trailing zeros;
- CDM lists whose order has no meaning are sorted by the canonical JSON of their elements;
- null and empty values are dropped;
- CDM `meta` fields (`globalKey`, `externalKey`, `location`) are excluded.

Which CDM lists count as unordered is to be listed in the spec.
