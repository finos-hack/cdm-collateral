```yaml
id: nw-decision-at-least-one-extra-validator
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;mJC-cSNUcSIERgohc5EwG-hofxewgPB0iLKa8X-NDHQ
  timestamp: 2026-12-22T03:35:43Z
  confidence: 0.9
createdAt: 2026-12-22T03:35:43Z
updatedAt: 2026-12-22T03:35:43Z
```
# Decision: a deal needs its transacting parties and at least one extra validator

Stated by the project owner (2026-12-21): banks and counterparties must validate, and in addition there has to be at
least one extra validator. Read by the maintainer as: the deal goes offline
(`nw-decision-no-reply-retry-then-offline`) when a transacting party or the last required extra validator does not
reply, and a rejection counts the same whichever party type sends it.

Open: whether one extra validator must be a regulator, as `nw-decision-regulator-observer-mandatory` says.
