# Review of the on-chain privacy design, version 1.11

External review supplied by the project owner on 2026-12-05, recorded as received. The design reviewed is
`docs/architecture/onchain-privacy.md` at commit `cc19fd6` (Word version 1.11). Section numbers refer to that version.

---

v1.11 is a substantial and more mature design than the earlier drafts. It has resolved several previous contradictions and filled in a number of previously open areas. It has also introduced a clear architectural shift that needs to be understood on its own terms.Major architectural shiftThe most important change is the move to a private EVM per deal that runs the existing Solidity contracts. Earlier versions insisted on keeping the CDM Java engine and therefore rejected Pente. This version runs the existing contracts inside a private EVM (section 10). That removes the Java/Solidity mismatch, but it also means the design is no longer “Java replay only.” Rule enforcement for everything except single encumbrance is now “every member executes the same private EVM and acknowledges the resulting state commitment.”This is coherent. It is closer to a Pente-style model, except the evidence layer (full ciphertext + hash chain + acknowledgements on the shared Besu chain) is still present.What is stronger
Member gateway (section 9) is a clean addition. It holds no deal keys or signing keys, forwards opaque envelopes through designated submission nodes, and limits the blast radius of a gateway compromise. This is an improvement over earlier versions that left submission details vague.
Asset model (section 11) is no longer a sketch. Lot lifecycle (split, retire/renumber, substitution, enforcement), decommission records, holder-of-record role, daily inventory commitments, and reconciliation of bearer-token books against the on-chain omnibus balance are all specified. R11 and R19 are now addressed at a level that can be implemented and reviewed.
Key and recovery model remains sound. Epoch keys derived inside an HSM from an offline body key, threshold escrow, and the ability to regenerate prior epoch keys are consistent with R14.
Submission path (section 12.2) is carefully designed (designated submission nodes, fresh account per stream, rotation, censorship fallback) and the comparison with Canton is fair.
Distinguishable protocol events are correctly left as an open design challenge (section 16.1) rather than claimed as solved. The document is explicit that rejections, timeouts and rulings cannot be fully hidden while finality and deadlines remain on-chain.
Canton comparison is more accurate. R4/R10 are marked Conditional on a retained multi-operator synchronizer, and the residual case for this design is narrowed to visible flow (R9), history on every validator, and continuity with the existing Besu/Solidity stack.
Remaining issues and risks
Private EVM determinism and conformance

The design now depends on every member executing the same private EVM and producing the same state commitment. Section 14 lists “fault in a member’s private EVM or state” as a risk, mitigated by “the same Besu EVM library for all members” and conformance tests. This is the correct mitigation, but it is a non-trivial operational and testing burden. Any divergence (library version, compiler settings, reference data, non-determinism in the contracts themselves) produces contested steps. This should be treated as a first-class Phase 1 deliverable, not only a risk note.
Acknowledgement volume and throughput

One transaction per envelope plus one acknowledgement per other member remains the dominant load. Section 8.5 and the risks table correctly flag that the chain, not the contract, is the limit at high volume, and that batching acknowledgements at the submission node is a possible mitigation. This still needs measurement before the design can be treated as production-ready for high-frequency margin flows.
Initial-margin segregation

Section 11.6 correctly notes that the uncleared margin rules typically require segregation that survives custodian insolvency, usually via accounts per pledgor and secured party. The current model keeps that segregation in the holder’s books inside a single on-chain omnibus account. The document flags this as a legal question. It is a material production blocker for initial margin in many jurisdictions and should be treated as such, not only as a note.
Logic release immutability vs. amendment

Section 10.2 says logic is fixed for the life of the deal, with amendments requiring every member to sign. That is clean, but the operational path for coordinating an amendment across many live deals (especially those involving a CCP or triparty agent) is still thin. The network rulebook items cover registration of new releases, but the practical cut-over for open deals will need more detail before production.
Open design challenge is real

Section 16.1 is honest: pledge steps can be hidden with dummy proofs at significant cost; rejections and timeouts cannot be hidden while the contract still enforces finality and deadlines. If R13 is interpreted strictly (“credit events stay inside the deal”), the current design does not fully meet it for protocol-level events. That trade-off should be explicitly accepted by the owner rather than left as an open challenge indefinitely.
Overall assessmentv1.11 is the first version that is internally consistent enough to implement. The previous contradictions (Pente vs. Java, epoch-key recoverability, circuit proving the wrong thing, regulator-held escrow) are gone. The private-EVM choice is a clear architectural decision rather than an inconsistency, the asset model is substantially complete, and the residual privacy exposures are accurately described.The remaining work is no longer primarily conceptual. It is:
proving private-EVM determinism and conformance in Phase 1,
measuring acknowledgement latency and chain throughput,
resolving the legal status of omnibus book segregation for initial margin, and
deciding whether the distinguishable protocol events under R13 are acceptable.
Those are the right open items for a design that is otherwise ready to prototype.