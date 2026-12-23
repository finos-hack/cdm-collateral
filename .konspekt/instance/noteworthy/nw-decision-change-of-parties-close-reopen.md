```yaml
id: nw-decision-change-of-parties-close-reopen
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;kI7IMKqqWfWhrGsfrW-wE0VkO-NjA4OmTN13k18D41w
  timestamp: 2026-12-23T16:38:41Z
  confidence: 0.85
createdAt: 2026-12-23T16:38:41Z
updatedAt: 2026-12-23T16:38:41Z
```
# Decision: a change of a deal's members closes the deal and opens a linked one, as in designs #1 and #2

Directed by the project owner (2026-12-23): stay close to designs #1 and #2. As in R16 and section 6 of
`artifact-onchain-privacy-design`:

- Novation, porting, CCP clearing, a change of holder of record, and any other change of validator close the deal
  and open a new one. Closing follows the old parties' agreement rule; opening follows the new parties'.
- The close step carries the prototype's CDM event (`CcpNovation`, `CcpPorting`).
- A joining party receives only the current state and its salt, and checks them against the old deal's last state
  commitment; it receives no history.
- The new deal's opening state names only the previous deal; the regulator validates both and can follow the chain
  back.
- A leaving party keeps its copy up to the close and receives nothing afterwards.
