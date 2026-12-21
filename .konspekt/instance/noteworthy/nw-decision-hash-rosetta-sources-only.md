```yaml
id: nw-decision-hash-rosetta-sources-only
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;R6cUyDEf9ROn4G2E2LYAOgvqYka91MskKA3WvTY6_FE
  timestamp: 2026-12-21T21:08:05Z
  confidence: 0.85
createdAt: 2026-12-21T21:08:05Z
updatedAt: 2026-12-21T21:08:05Z
```
# Decision: the spec hash covers Rosetta sources only; built jars are not hashed

Stated by the project owner (2026-12-21). The spec manifest (`nw-decision-spec-hash-manifest`) covers:

- common logic: the Rosetta sources of the CDM release and the `cdmx` extension, in public repositories;
- deal-specific logic: any Rosetta written for that deal;
- as text: the CDM release (7.7.0 for the prototype) and the generator version (`rune-maven-plugin` 10.15.1).

In a dispute the arbitrator generates code from these sources with the named generator and replays the step. Deal
parameters (thresholds, haircuts, elections) are data in the opening state, not logic.

Known limit: ten CDM functions reached by `cdmx` (date arithmetic, holidays, day counts, rounding) have no Rosetta
body and are implemented in Java by CDM. The CDM release name identifies them; the source hashes do not cover them.
The margin-call state functions (`Create_MarginCallState`, `NextMarginCallStep`) reach none of them, but the functions
that size a call do: `DeliveryAmountVM`, `ReturnAmountVM` and the GMSLA mark use `RoundToNearest`, and repo margin uses
the day-count and rounding functions. Holiday dates (`BusinessCenterHolidays`) are data supplied to CDM, not logic.
