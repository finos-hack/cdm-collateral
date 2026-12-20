```yaml
id: nw-decision-tamper-proof-against-participants
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;AWuV89B8rdM5ru5Msi3QGMBoo1JP9OHKAwjG3vCdW_E
  timestamp: 2026-12-20T18:26:07Z
  confidence: 0.8
createdAt: 2026-12-20T18:26:07Z
updatedAt: 2026-12-20T18:26:07Z
```
# Decision: the deal is tamper-proof against its participants

Stated by the project owner (2026-12-20): participants are free to change the deal if they all agree, and the deal is
tamper-proofed against the participants. Participants change the deal only by recorded amendment steps; they cannot
rewrite or hide a step that observers hold, even acting together. Observers take the place of a record held beyond the
deal's parties (R4 and R10 of the on-chain design). Whether R9 (visible flow) is dropped was not stated.
