```yaml
id: nw-decision-cdm-json-canonical-rules
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;VUOcP6yDiq8LHKfwPRyVqM_JuCDWmrQ-7mLGVIeSf6w
  timestamp: 2026-12-20T18:46:56Z
  confidence: 0.85
createdAt: 2026-12-20T18:46:56Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: RFC 8785 applies to deal state and events, with fixed rules for the CDM JSON fed into it

Confirmed by the project owner (2026-12-20). RFC 8785 is used for deal state and CDM events only; the logic is hashed
as files (`nw-decision-spec-hash-manifest`). Before canonicalization:

- decimals (amounts, quantities, rates) are JSON strings, with no exponent and no trailing zeros;
- null and empty values are dropped;
- CDM `meta` fields (`globalKey`, `externalKey`, `location`) are excluded.

No list is sorted: list order is preserved (`nw-decision-list-order-preserved`). The sorting rule first proposed
here was removed on 2026-12-22 (source `ni:///sha-256;vPBfWcQWU3ADUNK2pkikcExuQz_iSxKsFQF2hrNSHSI`).
