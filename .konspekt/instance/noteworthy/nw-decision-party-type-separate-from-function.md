```yaml
id: nw-decision-party-type-separate-from-function
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;mJC-cSNUcSIERgohc5EwG-hofxewgPB0iLKa8X-NDHQ
  timestamp: 2026-12-22T03:35:43Z
  confidence: 0.9
createdAt: 2026-12-22T03:35:43Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: party type and function in a deal are separate

Stated by the project owner (2026-12-21). Banks, counterparties, regulators and custodians all observe and validate;
validating is a function, not a party type. Banks and counterparties (those lending and borrowing) must validate. The
function list drafted from this (transact, validate, supply data, carry out instructions) is in
`concept-deal-functions` and is the maintainer's wording. This replaces the participant and observer roles of
`concept-deal-participant-observer`.
