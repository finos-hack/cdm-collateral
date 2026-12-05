```yaml
id: nw-decision-member-gateway
kind: decision
review: proposed
provenance:
  conversationId: onchain-data-protection
  sourceRef: ni:///sha-256;c-SAq0lPFMs5mTku8XpKOuN1z9jZaCRPdLw8-nH2OOE
  timestamp: 2026-12-05T14:57:21Z
  confidence: 0.85
createdAt: 2026-12-05T14:57:21Z
updatedAt: 2026-12-05T14:57:21Z
```
# Decision: a Java member gateway that moves opaque envelopes and holds no deal keys

Agreed by the project owner (2026-12-05): each member's gateway is rewritten in Java and runs as its own process. It
sends envelopes and acknowledgements as opaque bytes through submission nodes from a fresh account per stream, follows
the member's streams from its own node, and calls time-outs. Deal, epoch and signing keys stay in the HSM, used by the
collateral service. The TypeScript gateway (162 collateral routes, node-key signing) serves each flow until it moves.

Recorded in `docs/architecture/onchain-privacy.md` section 9.
