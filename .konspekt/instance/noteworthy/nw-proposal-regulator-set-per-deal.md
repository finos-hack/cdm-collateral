```yaml
id: nw-proposal-regulator-set-per-deal
kind: decision
review: accepted
provenance:
  conversationId: regulatory-landscape
  sourceRef: ni:///sha-256;YAaPVleX1iKcr40XuNLxGj4950I9N7SlpAt4kNhRwiU
  timestamp: 2026-12-20T14:25:16Z
  confidence: 0.6
createdAt: 2026-12-20T14:25:16Z
updatedAt: 2026-12-20T14:27:42Z
```
# Proposed decision: a per-deal set of regulators replaces the single regulator key

Proposed by the maintainer and accepted by the project owner (2026-12-20). The regulators entitled to a deal depend on the
members' entity types, the agreement type and the jurisdiction (CFTC, Fed, OCC, FDIC, SEC, OFR and non-US authorities;
`artifact-regulatory-landscape` section 2). The opening envelope would carry the header key encrypted to each
regulator in that set, possibly with a different header field set per agency. This would amend
`nw-decision-regulator-key-in-opening-envelope`, which names one regulator.

Related question, also open: whether the header key serves only as a completeness check, since the CFTC, OFR and the Fed
already receive amounts and collateral detail through existing reports (`artifact-regulatory-landscape` section 4).
