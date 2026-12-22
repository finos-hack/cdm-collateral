```yaml
id: nw-statement-test-result-mechanism
kind: statement
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;A4dZTMMCcjHBDhj--U-0xpSO7lfp28wUxtIeC6Q638U
  timestamp: 2026-12-22T18:02:21Z
  confidence: 0.6
createdAt: 2026-12-22T18:02:21Z
updatedAt: 2026-12-22T18:07:28Z
```
# Statement (maintainer): proposed mechanism for signed test results

Proposed 2026-12-22, not decided.

- **Test cases are data, not code:** each case is a starting state, an event, and the expected state commitment. The
  case set is hashed like the logic, so nobody has to check test code.
- **The amendment step carries** the new logic hash and the case-set hash. The proposer supplies the cases; other
  parties may add cases before signing, which gives a new case-set hash.
- **Every transacting party and at least one extra validator** (the agreement rule, owner, 2026-12-22) run the cases with its own implementation and signs a result record: logic hash, case-set hash,
  CDM release and generator version used, pass or fail per case, time.
- **Sharing:** the record goes with the party's signature on the amendment to the other transacting parties and the
  extra validators, and is kept in every validator's copy as evidence.
- **Optional per deal:** a flag set at opening says whether an amendment needs passing result records from every
  transacting party and at least one extra validator before it can become final; validators check this like any rule. The same records can be used for
  the logic agreed at opening.
