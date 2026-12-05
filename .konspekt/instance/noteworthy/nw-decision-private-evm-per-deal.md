```yaml
id: nw-decision-private-evm-per-deal
kind: decision
review: proposed
provenance:
  conversationId: onchain-data-protection
  sourceRef: ni:///sha-256;38ddEzQq-8OoDbOkg6Pv2RN7tqjHPp8a8uzMax-Ptt4
  timestamp: 2026-12-05T14:15:05Z
  confidence: 0.85
createdAt: 2026-12-05T14:15:05Z
updatedAt: 2026-12-05T14:15:05Z
```
# Decision: deal logic runs in a private EVM per deal, carried in envelopes on the shared chain

Agreed by the project owner (2026-12-05), replacing member replay of the CDM Java engine:

- Goals for the logic: agreed by every member and visible to authorised observers; immutable once agreed; evidence
  that exactly that logic was executed.
- Each member runs a private EVM per deal (Besu EVM as a library). The deal logic is the existing Solidity contracts,
  adapted (no calls to shared-chain contracts, no token transfers, roles from per-deal keys), published as a logic
  release with one hash for all flows.
- The opening envelope fixes the release hash and EVM rule set; every member signs it. Observers (regulator,
  arbitrator) see and verify the hash; they do not sign. Only an amendment step signed by every member changes it.
- Each step is an encrypted EVM transaction; acknowledgements attest a salted hash of the private state root.
- Paladin Pente assessed (docs read 2026-12-05): same execution model (Besu EVM library, all-member endorsement), but
  transactions and state travel off-chain with no encrypted copy on the chain and no documented recovery, so the
  Paladin runtime is not used.

Recorded in `docs/architecture/onchain-privacy.md` section 9 and the sections that depend on it.
