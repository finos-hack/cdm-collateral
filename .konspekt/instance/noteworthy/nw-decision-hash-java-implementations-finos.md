```yaml
id: nw-decision-hash-java-implementations-finos
kind: decision
review: accepted
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;LUs3PFprTm3Jml9xDhwvSq2JhnvIg7gMfgKakyAIXbU
  timestamp: 2026-12-23T01:06:00Z
  confidence: 0.85
createdAt: 2026-12-23T01:06:00Z
updatedAt: 2026-12-23T18:06:06Z
```
# Decision: the spec hash also covers the Java source of code-implemented functions, which must live in FINOS repositories

Accepted by the project owner (2026-12-22). Rosetta cannot express rounding or date arithmetic, so CDM implements such
functions in Java and marks them `[codeImplementation]` (49 in CDM 7.7.0; `cdmx` calls `RoundToNearest`,
`RoundToPrecision`, `DateDifference`, `LeapYearDateDifference` and `CalculationPeriod` directly). The spec manifest
lists the Java source files of every such function a deal reaches, alongside the Rosetta sources. These Java sources
must live in a FINOS repository or repositories; CDM's own are published by FINOS with each release. Proposing rounding
and date operations for Rosetta to FINOS is a later contribution.

Which FINOS repository is not fixed: `finos-hack` is probably not the production home, and the design assumes there
will be a FINOS repository (owner, 2026-12-22, source `ni:///sha-256;GSXK70DZBDRp8IfH5KXfrZEF55GknPjlrByAn_7AqCA`).

Closes the known limit recorded in `nw-decision-hash-rosetta-sources-only`.
