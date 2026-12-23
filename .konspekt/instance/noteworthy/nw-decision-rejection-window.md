```yaml
id: nw-decision-rejection-window
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;y1HCMrhmugyP6vlEFWz6LMEr2eji-e1EbJcJKrWUhtE
  timestamp: 2026-12-20T18:33:54Z
  confidence: 0.7
createdAt: 2026-12-20T18:33:54Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: a step is final after k observer acknowledgements and no observer rejection within a set window

Chosen by the project owner (2026-12-20, option (a), bounded wait). A rejection from any observer outweighs any number
of acknowledgements. A step becomes final once k observers have acknowledged it and no rejection has arrived within a
set window; a rejection that arrives after the window stops the deal from that step on. Every observer answering
before finality (option (b)) was not chosen, because it would make every observer's availability a condition of
progress. Refines `nw-decision-finality-participants-and-k-of-m-observers` and applies
`nw-decision-observer-rejection-stops-deal`. Window length not set.
