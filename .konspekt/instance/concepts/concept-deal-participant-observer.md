```yaml
id: concept-deal-participant-observer
label: Deal participant and deal observer
aliases: [deal participant, deal observer, deal roles, content observer]
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;AWuV89B8rdM5ru5Msi3QGMBoo1JP9OHKAwjG3vCdW_E
  timestamp: 2026-12-20T18:26:07Z
  confidence: 0.85
createdAt: 2026-12-20T18:26:07Z
updatedAt: 2026-12-23T18:06:06Z
```
Two roles in a replicated deal (project owner, 2026-12-20).

- **Participant.** Sends data and signals into the deal (events, calls, responses). Validates every step by replaying
  it. Participants may change the deal if all of them agree, through an amendment step every participant signs.
- **Observer.** Sends no data or signals and cannot change the deal. Receives every step, replays the deal logic under
  the spec (a content observer), and acknowledges the step. Holds its own copy of the record, so the deal is
  tamper-proof against the participants, including all of them acting together.
