```yaml
id: nw-decision-test-result-mechanism-ctrf-intoto
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;G1tYPnCn7aJh5TKTyKiOiKlLu-MC97wCZq7hepWZ2lI
  timestamp: 2026-12-23T04:23:16Z
  confidence: 0.85
createdAt: 2026-12-23T04:23:16Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: test-result mechanism, with CTRF results in a signed in-toto statement

Confirmed by the project owner (2026-12-22): the mechanism of `nw-statement-test-result-mechanism`, with these formats.

- Test cases are data (starting state, event, expected state commitment) in CDM JSON; the case set is hashed and the
  amendment carries its hash next to the logic hash. No existing standard fits the cases.
- Every transacting party and at least one extra validator run the cases (agreement rule).
- Results are a CTRF (Common Test Report Format) report: one entry per case with pass or fail, and the environment
  (CDM release, generator version). Canonicalized with RFC 8785 before hashing.
- The report is wrapped in an in-toto statement whose subject is the logic hash and the case-set hash, signed in a
  DSSE envelope with the tester's P-256 key.
- Records are shared under the agreement rule and kept in every validator's copy. A flag set at opening says whether
  an amendment needs passing records before it can become final; optional for now.
