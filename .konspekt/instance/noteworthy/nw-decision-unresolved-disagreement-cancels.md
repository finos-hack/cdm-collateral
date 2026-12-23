```yaml
id: nw-decision-unresolved-disagreement-cancels
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;fpdagXu2H51Me9NvbdKzakblS3qkqzccgbiO_lIAG4U
  timestamp: 2026-12-23T03:48:01Z
  confidence: 0.85
createdAt: 2026-12-23T03:48:01Z
updatedAt: 2026-12-23T03:48:01Z
```
# Decision: an unresolved disagreement cancels the deal after a fix period (default 24 hours, set per deal)

Agreed by the project owner (2026-12-22). Applies to a mismatch at recovery and to a step on which validators
disagree; replaces the indefinite limbo of `nw-decision-rejected-by-all-or-limbo`.

- The parties have a fix period, set per deal at opening, default 24 hours.
- If it ends without a fix, the deal is cancelled. Each party adds a signed cancellation record to its own copy,
  naming the latest step it holds and the reason, and sends it to all other parties. Each party keeps its copy
  unchanged as evidence.
- The holder of record leaves the collateral where it is until dispute resolution or a court instructs otherwise.
- The dispute is resolved outside the protocol.

A step rejected by all validators is still only discarded, and the deal continues.
