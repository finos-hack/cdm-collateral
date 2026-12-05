```yaml
id: task-im-segregation-blocker
type: task
title: Initial margin segregation as a production blocker
status: resolved
review: proposed
provenance:
  conversationId: onchain-data-protection
  sourceRef: ni:///sha-256;ZhYwL8jjsu4qbW0fz-tTnPlPoIJynPeHI1Bfr_FsKKE
  timestamp: 2026-12-05T19:40:34Z
  confidence: 0.8
createdAt: 2026-12-05T19:40:34Z
updatedAt: 2026-12-05T20:37:59Z
```
# Task: Initial margin segregation as a production blocker

Treat book segregation of initial margin inside one on-chain omnibus account as a production blocker, not a note: state the condition for production use and what the design does for initial margin if book segregation is not accepted (review, "Initial-margin segregation"). Source: `artifact-review-onchain-privacy-v1-11`.

Resolved 2026-12-05: accepted by the project owner; recorded in `docs/architecture/onchain-privacy.md` sections
11.6 (production gate wording and segregated-account fallback), 14 (risk row) and 16.4 (conditions before production).
