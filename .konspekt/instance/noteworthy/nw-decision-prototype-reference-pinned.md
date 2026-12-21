```yaml
id: nw-decision-prototype-reference-pinned
kind: decision
review: proposed
provenance:
  conversationId: ephemeral-deal-replication
  sourceRef: ni:///sha-256;TLcxBPJTnb4BlFEfNrjkG-ZhjCnheS-THaw7LnJoP4E
  timestamp: 2026-12-21T03:12:01Z
  confidence: 0.85
createdAt: 2026-12-21T03:12:01Z
updatedAt: 2026-12-21T03:12:01Z
```
# Decision: the prototype's reference is cdm-java 7.7.0, the cdmx jar from a pinned commit of cdm-ext, on Java 21

Confirmed by the project owner (2026-12-20). The authoritative code (`nw-decision-cdm-generated-code-authoritative`)
for the prototype is `org.finos.cdm:cdm-java` 7.7.0 as published on Maven Central, the `cdmx` jar built from `cdm-ext/`
at a pinned commit (generated with `rune-maven-plugin` 10.15.1), run on Java 21. The commit is to be named.
