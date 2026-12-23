```yaml
id: nw-decision-deal-source-over-secure-api
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;R6cUyDEf9ROn4G2E2LYAOgvqYka91MskKA3WvTY6_FE
  timestamp: 2026-12-21T21:08:05Z
  confidence: 0.8
createdAt: 2026-12-21T21:08:05Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: deal-specific Rosetta source is sent with its hash over secure APIs, not kept in a repository

Stated by the project owner (2026-12-21): keeping the source in a repository would mean protecting that repository, so
the source and its hash are sent directly between the parties over secure APIs. Read by the maintainer as applying to
deal-specific source; common sources stay in public repositories. Each party keeps its own copy, since there is no
shared store to fetch it from later.
