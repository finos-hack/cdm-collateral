```yaml
id: nw-decision-spec-upgrade-by-amendment
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;TLcxBPJTnb4BlFEfNrjkG-ZhjCnheS-THaw7LnJoP4E
  timestamp: 2026-12-21T03:12:01Z
  confidence: 0.8
createdAt: 2026-12-21T03:12:01Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: a running deal moves to a new spec version only by an amendment every participant signs

Confirmed by the project owner (2026-12-20). A new CDM release or a new `cdmx` build gives a new spec hash. A running
deal keeps its spec hash until every participant signs an amendment step naming the new one; observers acknowledge it
and have no veto (`nw-decision-amendment-all-participants`).
