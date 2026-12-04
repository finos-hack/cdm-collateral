```yaml
id: nw-decision-requirements-r11-r19
kind: decision
review: proposed
provenance:
  conversationId: onchain-data-protection
  sourceRef: ni:///sha-256;fYibSCfJ8hvlfjCGnj3kZRCDEHka6XtSmDj8WSBMOw8
  timestamp: 2026-12-04T00:52:49Z
  confidence: 0.9
createdAt: 2026-12-04T00:52:49Z
updatedAt: 2026-12-04T23:02:20Z
```
# Decision: the owner's verdicts on the maintainer-proposed requirements R11 to R19

Reviewed one at a time by the project owner on 2026-12-03 (America/New_York); all nine accepted with revised text. Text as recorded in
`docs/architecture/onchain-privacy.md` section 2.2.

| Requirement | Verdict | Date |
|---|---|---|
| R11 Single encumbrance | Accepted with revised text (pledge-style flows; relies on holder's books) | 2026-12-03 |
| R12 Timeliness | Accepted with revised text (acknowledgement round trip; deadline ordering) | 2026-12-03 |
| R13 Credit events stay inside the deal | Accepted with revised text (business events hidden; protocol events visible) | 2026-12-03 |
| R14 Proof by one party | Accepted with revised text (other members; escrow route; admissibility outside scope) | 2026-12-03 |
| R15 Independence between deals | Accepted with revised text and an added clause on off-chain legal action against bad-faith actors | 2026-12-03 |
| R16 Change of parties | Accepted with revised text; header carries only the immediately previous stream id, earlier streams traversed recursively | 2026-12-03 |
| R17 Retention and erasure | Accepted with revised text; members may keep off-chain copies under their own retention policies; post-quantum choice for public-key wrapping goes to the phase 1 specification | 2026-12-03 |
| R18 Finality stated precisely | Accepted with revised text (recorded, final on the ledger, legally settled) | 2026-12-03 |
| R19 Link to the real asset | Accepted with revised text; books-to-balance proof added to the daily inventory commitment (section 9.7, phase 3) | 2026-12-03 |

Owner, 2026-12-04: R17 is demonstrated in phase 4 by destroying every key copy of one closed test deal and showing
its envelopes no longer open.
