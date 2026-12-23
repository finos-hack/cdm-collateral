```yaml
id: nw-decision-at-least-one-extra-validator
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
# Decision: a deal needs its transacting parties and at least one extra validator

Stated by the project owner (2026-12-21): banks and counterparties must validate, and in addition there has to be at
least one extra validator. Read by the maintainer as: the deal goes offline
(`nw-decision-no-reply-retry-then-offline`) when a transacting party or the last required extra validator does not
reply, and a rejection counts the same whichever party type sends it.

Confirmed by the owner the same day: a regulator must still validate every deal
(`nw-decision-regulator-observer-mandatory`), so it is always one of the extra validators.
