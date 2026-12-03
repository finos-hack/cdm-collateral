```yaml
id: nw-assumption-design-metadata-exposure
kind: assumption
status: unvalidated
review: proposed
provenance:
  conversationId: onchain-data-protection
  sourceRef: ni:///sha-256;X-g-NMWOTZhXnJxyNlxbQNlLPjH5h4t887kEpv7_CAM
  timestamp: 2026-12-03T13:13:36Z
  confidence: 0.75
createdAt: 2026-12-03T13:13:36Z
updatedAt: 2026-12-03T13:13:36Z
```
# Assumption: under the encrypted-streams design, every participant sees deal metadata but no deal data

Under the design in `docs/architecture/onchain-privacy.md`, every participant sees, by requirement R9: that a stream
exists, its step count and timing; the number of members; which steps are pledges, rejections, timeouts, rulings or
member changes (section 10.1); envelope size classes; and token movements between holders' omnibus accounts
(section 9.6). It sees no parties, amounts, assets or CDM content.

Unvalidated: what an outsider can infer from this metadata is measured in phase 1. Related open challenge:
`nw-open-challenge-distinguishable-steps`.

Supersedes `nw-assumption-besu-visibility` (owner, 2026-12-03) for the period after each flow moves.
