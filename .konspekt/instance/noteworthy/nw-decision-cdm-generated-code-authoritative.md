```yaml
id: nw-decision-cdm-generated-code-authoritative
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;UL_PmkwCPqZzCI2Oe7pElIro__R2OaOu53Qqoxvm4H4
  timestamp: 2026-12-20T18:50:04Z
  confidence: 0.85
createdAt: 2026-12-20T18:50:04Z
updatedAt: 2026-12-20T18:50:04Z
```
# Decision: the code generated from the CDM release is the authoritative reference for disputes

Stated by the project owner (2026-12-20): the CDM code must be authoritative; a conformance suite is not the
authority, because checks are themselves code and checking code with code does not end. When implementations disagree
on a step, or an observer rejects one, the arbitrator replays the step with the code generated from the deal's CDM
release and its extensions, and that result decides. A conformance suite may still be used as tests.
