```yaml
id: concept-deal-functions
label: Functions in a deal
aliases: [deal function, validator, extra validator, transacting party]
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;mJC-cSNUcSIERgohc5EwG-hofxewgPB0iLKa8X-NDHQ
  timestamp: 2026-12-22T03:35:43Z
  confidence: 0.9
createdAt: 2026-12-22T03:35:43Z
updatedAt: 2026-12-22T18:07:28Z
```

What a party does in a replicated deal, separate from what type of party it is.

- **Observe:** have access to the deal's data. Every validator observes; an oracle does not.
- **Transact:** send data and signals, sign steps, change the deal if all transacting parties agree. Banks and
  counterparties.
- **Validate:** receive and replay every step, compare hashes, acknowledge or reject, keep a copy. Mandatory for
  transacting parties; also done by regulators and custodians. A validator that does not transact is an extra
  validator.
- **Supply data:** provide signed inputs. Oracles.
- **Carry out instructions:** move or lock collateral after a final step and confirm it. Holders of record and
  triparty agents.

**Agreement rule.** All transacting parties (or all other transacting parties, for recovery) plus at least one extra
validator. Applies to every deal-impacting matter (owner, 2026-12-22): a step becoming final, recovery of a lost copy,
amendments including changes of logic, and signed test results.
