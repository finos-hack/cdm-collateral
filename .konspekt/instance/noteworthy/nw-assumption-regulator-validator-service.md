```yaml
id: nw-assumption-regulator-validator-service
kind: assumption
status: unvalidated
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;7fQB-2NQzQs39F7sWiLHRBHyJK8WHwcMt8n-pomEdsg
  timestamp: 2026-12-20T17:35:44Z
  confidence: 0.6
createdAt: 2026-12-20T17:35:44Z
updatedAt: 2026-12-23T18:06:06Z
```
# Assumption: the regulator, or another third party, can run an always-on validator service

Stated by the project owner (2026-12-19): whether a regulator takes part is an industry decision made outside the
protocol, and running a validator service "isn't that big of a deal". The design relies on a third replica that is
online for every step. Not validated: the maintainer's comparison (2026-12-20) names the regulator's liveness and its
access to the full deal as the main weaknesses, and lists as open whether the third replica should instead be a
neutral utility or notary.
