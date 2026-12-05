# Implementation plan: on-chain privacy design (V2)

Plan for building the design in `docs/architecture/onchain-privacy.md` (Word version 1.12) in the prototype, in the
four phases of its section 15. Section numbers below refer to that document.

Each phase ends with something that runs on the local Besu network and a set of exit criteria. A requirement counts as
shown only when its phase's exit criteria pass. Flows that have not moved keep running on the current, fully visible
contracts until phase 4 moves them.

## Overview

```mermaid
flowchart LR
  B["Before phase 1<br/>ADRs, phase 1 specification,<br/>release pipeline"]
  P1["Phase 1<br/>envelope log, private EVM,<br/>member gateway, holder books<br/>one margin call flow"]
  P2["Phase 2<br/>regulator header key,<br/>disputes and rulings,<br/>proof by one party"]
  P3["Phase 3<br/>encumbrance proof,<br/>lot lifecycle,<br/>books-to-balance proof"]
  P4["Phase 4<br/>escrow, member change,<br/>key destruction, amendments,<br/>remaining flows"]
  B --> P1 --> P2 --> P3 --> P4
```

| Phase | Shows | Main code areas |
|---|---|---|
| Before 1 | Nothing runs yet; decisions and specifications are fixed | `docs/`, `.github/workflows/`, `services/collateral/pom.xml`, `cdm-ext/pom.xml` |
| 1 | R1, R3, R4, R5, R6, R9, R10, R15, R18 on `flow-im-margin-call-pledge`; conformance; throughput | `contracts/`, `services/collateral/`, new Java member gateway, `besu/`, `console/e2e/` |
| 2 | R2, R14 | `services/collateral/`, regulator and arbitrator tools, `console/` |
| 3 | R11, R19, R12 for pledge steps | circuit, `contracts/`, holder of record service |
| 4 | R16, R17, R8 across all flows | all of the above; retirement of the fully visible path |

## Before phase 1

| # | Work package | Depends on | Done when |
|---|---|---|---|
| B1 | **Branch and release.** Merge the design branch into `main`; tag the current fully visible prototype as a release. Timing is the owner's decision. | | The design is on `main`, and the fully visible prototype can be checked out from a tag |
| B2 | **Architecture decision records.** Encrypted deal streams; private EVM per deal; member gateway; omnibus holding (supersedes the record on initial margin segregation by the control contract); envelope log versioning; update of the record on prototype ledgers (Canton no longer planned). | B1 | Each record exists with links to the records it supersedes |
| B3 | **Phase 1 specification.** Envelope encoding and size classes; envelope log functions, events and storage (section 8); cryptographic suite: authenticated encryption for header and body, HKDF parameters for epoch keys, signature scheme for per-deal keys, post-quantum or hybrid encryption for header-key delivery and escrow shares (R17); state commitment and salt derivation (section 10.8); private EVM execution parameters; member gateway API (section 9.2); signed reference data format (section 10.5). | B2 | A developer can implement the envelope log, the gateway and the private EVM runtime from it without further decisions |
| B4 | **Release pipeline.** Release versions for `cdm-ext` in place of the snapshot; fixed build output timestamp; pinned Solidity compiler and settings; a release workflow publishing artifact digests, the logic release hash and SLSA provenance (replay review finding 8; section 10.1). | B3 | Two clean builds of the same commit give the same digests and the same release hash |

## Phase 1: one margin call flow on encrypted streams

Flow: `flow-im-margin-call-pledge` (`MarginCall` and `CollateralControl`).

| # | Work package | Depends on | Done when |
|---|---|---|---|
| 1.1 | **Envelope log contract** (section 8): stream state, functions, events, deadline and ruling handling. State-machine and property tests, for example: a step is never Final without every acknowledgement; a Voided step never becomes Final. | B3 | Contract and property tests pass in CI |
| 1.2 | **Logic registry and reference data registry contracts** (sections 10.1, 10.5) | B3 | A release and a signed dataset can be registered and read |
| 1.3 | **Private EVM runtime** in the Java service: Besu EVM library, one world state per deal, the execution parameters and block context of section 10.8, salted state commitment | B3 | A recorded transaction gives the same commitment on two machines |
| 1.4 | **Adapted contracts.** `MarginCall` and `CollateralControl` without calls to shared-chain contracts, without token transfers, with roles from per-deal keys; prices and haircuts as transaction inputs (section 10.4). Built as the first logic release. | 1.3, B4 | The flow's existing scenarios pass inside the private EVM |
| 1.5 | **Keys and envelopes.** SoftHSM through PKCS#11 as the prototype HSM; deal root key exchange (simulated offline); header and body keys; one-business-day epoch keys by HKDF in the HSM; per-deal signing keys; encryption, padding and signing of envelopes (sections 5, 6). | B3 | An envelope built by one member opens on another member and not on a third node |
| 1.6 | **Member gateway in Java** (section 9): the operations of 9.2; submission through submission nodes from a fresh account per stream; re-sending; rotation; following the member's streams; time-out calls. No deal keys. | 1.1, B3 | A member submits, follows and acknowledges a stream through it; a gateway restart loses nothing |
| 1.7 | **Network.** Two submission nodes party to no deal; validator set of four with one party to no deal; network acknowledgement deadline and arbitrator key set to prototype values (rulebook items 1 to 4). | 1.1 | The local network starts with them from `besu/` |
| 1.8 | **Holder of record and omnibus holding** for the flow's assets: tokens minted into the holder's omnibus account; the holder's books; book entries on Final steps; `TokenizedCollateral` mint restricted to the issuer (section 11.6). No proof yet. | 1.4, 1.6 | A pledge, return and enforcement change the holder's books and move no token on-chain |
| 1.9 | **Replay review findings.** Fix findings 1 to 7 and 9 to 11 of `docs/analysis/replay-determinism-review.md` (finding 8 is B4): values read live are carried in the transaction; dates from the envelope; locale and rounding fixed. | 1.4 | The findings' locations no longer read live values or the local clock |
| 1.10 | **Console and end-to-end.** The flow's live spec runs on encrypted streams; an outsider view shows what a non-member sees on the chain. | 1.5 to 1.9 | The live spec passes in CI; the outsider view shows no party, amount or asset |
| 1.11 | **Conformance demonstration** (section 10.8): conformance suite, determinism check, soak run. | 1.4, 1.10 | The four acceptance criteria of section 10.8 pass |
| 1.12 | **Measurement** (section 8.5): time to Recorded and Final, sustained throughput, gas, member-side time, parallel execution; what an outsider can infer from timing and step types. | 1.10 | Targets met, or the stated actions applied and capacity recorded; the metadata exposure is measured |

Exit criteria: R1, R3, R4, R5, R6, R9, R10, R15 and R18 shown on the flow; 1.11 and 1.12 complete.

## Phase 2: regulator access and proof by one party

| # | Work package | Depends on | Done when |
|---|---|---|---|
| 2.1 | **Regulator header key** in every opening envelope, encrypted to the regulator's public key; a regulator reader that decrypts headers, checks each stream's logic release hash against the registry, and reports any opening it cannot open (section 13). | Phase 1 | The regulator sees parties, agreement type and event types of every stream, and nothing else |
| 2.2 | **Disputes and rulings.** Rejection to Contested; time-out to TimedOut; ruling envelopes signed with the network arbitrator key; late acceptance by ruling (section 7). | Phase 1 | Each state change of section 7's diagram is exercised by a test |
| 2.3 | **Arbitrator and verifier tool.** Takes epoch keys, reads a stream in chain order, executes it in a private EVM under the deal's release and checks every commitment (sections 10.3, 13). | 2.2 | The tool reproduces every commitment of a recorded stream |
| 2.4 | **Proof by one party** (R14): a member regenerates epoch keys for a range of business days in its HSM and hands them over; the tool from 2.3 verifies the stream without the other members. | 2.3 | One member alone proves a disputed day's steps |

Exit criteria: R2 and R14 shown.

## Phase 3: single encumbrance

| # | Work package | Depends on | Done when |
|---|---|---|---|
| 3.1 | **Encumbrance circuit**: nullifier derivation and inventory membership (section 11); choice of proving system; independent review of the circuit. | Phase 2 | Circuit and its review complete |
| 3.2 | **Proof verifier, nullifier set and inventory commitments contracts**, with the nullifier set's list of envelope log versions allowed to insert (sections 8.7, 11). | 3.1 | A second pledge of the same lot is rejected on-chain |
| 3.3 | **Holder of record, full**: daily inventory commitment; nullifier derivation in the HSM; lot lifecycle (split, retire and renumber, substitution, enforcement); decommission records in the encrypted body (sections 11.2, 11.3). | 3.2 | Each lifecycle event of section 11.2 runs on the IM flow |
| 3.4 | **Books-to-balance proof** with each inventory commitment (section 11.7). | 3.3 | A commitment whose books exceed the omnibus balance is rejected |
| 3.5 | **Selective prover** in the member stack, and pledge steps carrying nullifier and proof. | 3.1, 3.3 | Pledge steps of the IM flow carry verified proofs |
| 3.6 | **Proving time and pledge-step load** measured against R12 and section 8.5. | 3.5 | Proving time per pledge is recorded and within the flow's deadlines |

Exit criteria: R11 and R19 shown on pledge, substitution, return and enforcement; R12 met for pledge steps.

## Phase 4: escrow, member change, key destruction and the remaining flows

| # | Work package | Depends on | Done when |
|---|---|---|---|
| 4.1 | **Threshold escrow**: Shamir 2-of-3 split of the body key inside the HSM; shares encrypted to the three holders; escrow release record contract; release conditions (section 6.1). | Phase 3 | Two holders recover a body key; one holder alone cannot |
| 4.2 | **Member change**: close and reopen; state and salt handed to the joining member and checked against the last commitment; previous stream named in the new header and followed back by the regulator (sections 6, 13). | Phase 3 | A porting or novation runs end to end; the joining member cannot read earlier envelopes |
| 4.3 | **Key destruction demonstration** (R17): every key copy of one closed test deal destroyed; its envelopes no longer open. | 4.1 | No party, escrow holder or the regulator can open the deal afterwards |
| 4.4 | **Moving open deals to a new release** (section 10.9): release kinds, migrations, amendment steps, bulk handling. | Phase 3 | A required release moves a set of open streams; a stream whose member does not sign stays on its release |
| 4.5 | **Remaining CSA flows** on `MarginCall`, `CollateralControl` and `PortfolioReconciliation`: `flow-vm-margin-call-transfer`, `flow-substitution`, `flow-return`, `flow-revaluation-top-up`, `flow-call-cancellation`, `flow-call-replacement`, `flow-interest-on-cash`, `flow-agreement-amendment`, `flow-settlement-netting`, `flow-allocation`, `flow-default-enforcement`, `flow-close-out-netting`, `flow-two-way-im-default`, `flow-registered-collateral`, `flow-reconciliation` | 4.4 | Each flow's live spec passes on encrypted streams; conformance corpus extended |
| 4.6 | **GMSLA flows** on `SecuritiesLoan`: `flow-gmsla-terms`, `flow-gmsla-loan-delivery-return`, `flow-gmsla-marking`, `flow-gmsla-rebate`, `flow-gmsla-lending-fee`, `flow-gmsla-recall`, `flow-gmsla-substitution`, `flow-gmsla-default-close-out`, `flow-registered-collateral-gmsla` | 4.4 | As 4.5 |
| 4.7 | **Repo flows** on `RepoSettlement`: `flow-repo-gmra-terms`, `flow-repo-purchase-repurchase`, `flow-repo-buy-sell-back`, `flow-repo-reprice`, `flow-repo-adjustment`, `flow-repo-income`, `flow-repo-pair-off`, `flow-repo-roll`, `flow-repo-substitution`, `flow-repo-default-close-out` | 4.4 | As 4.5 |
| 4.8 | **Triparty flows** on `TripartySettlement`, with the triparty agent as holder of record: `flow-triparty-terms`, `flow-triparty-trade-start`, `flow-triparty-trade-end`, `flow-triparty-revaluation`, `flow-triparty-substitution`, `flow-triparty-reporting`, `flow-registered-collateral-triparty` | 4.4 | As 4.5 |
| 4.9 | **CCP flows** on `CcpClearing`: one stream per member with the CCP and one rulebook stream; `flow-ccp-clearing`, `flow-ccp-margin`, `flow-ccp-membership`, `flow-ccp-default`, `flow-ccp-porting` (uses 4.2) | 4.2, 4.4 | As 4.5 |
| 4.10 | **Retirement of the fully visible path**: `RecordKeeperRegister` replaced by the record keeper's confirmation envelope; the oracle's public default flag replaced by notices in deal streams (`flow-oracle-update`); the TypeScript gateway and the per-flow contracts on the shared chain removed. | 4.5 to 4.9 | No deal data is readable on the shared chain by a non-member |
| 4.11 | **Throughput at the full flow mix** (R8): the measurement of 1.12 repeated with every flow. | 4.10 | Capacity under the full mix recorded |

Exit criteria: R16, R17 and R8 shown; no flow runs on the fully visible path.

## Outside this plan

- **Conditions before production** (section 16.3), including the legal opinion on initial margin segregation.
- **Network rulebook** (section 16.2): the prototype uses placeholder values (1.7); the rulebook itself is not
  written here.

## Tracking

Each work package is a task under the goal `goal-implementation-v2` in the project's konspekt records.

| # | Task |
|---|---|
| B1 | `task-v2-b1-branch-release` |
| B2 | `task-v2-b2-adrs` |
| B3 | `task-v2-b3-phase1-spec` |
| B4 | `task-v2-b4-release-pipeline` |
| 1.1 | `task-v2-1-1-envelope-log` |
| 1.2 | `task-v2-1-2-registries` |
| 1.3 | `task-v2-1-3-private-evm-runtime` |
| 1.4 | `task-v2-1-4-adapted-contracts` |
| 1.5 | `task-v2-1-5-keys-envelopes` |
| 1.6 | `task-v2-1-6-member-gateway` |
| 1.7 | `task-v2-1-7-network` |
| 1.8 | `task-v2-1-8-holder-omnibus` |
| 1.9 | `task-v2-1-9-replay-findings` |
| 1.10 | `task-v2-1-10-console-e2e` |
| 1.11 | `task-v2-conformance-demonstration` |
| 1.12 | `task-v2-throughput-measurement` |
| 2.1 | `task-v2-2-1-regulator-header-key` |
| 2.2 | `task-v2-2-2-disputes-rulings` |
| 2.3 | `task-v2-2-3-arbitrator-tool` |
| 2.4 | `task-v2-2-4-proof-by-one-party` |
| 3.1 | `task-v2-3-1-encumbrance-circuit` |
| 3.2 | `task-v2-3-2-proof-contracts` |
| 3.3 | `task-v2-3-3-holder-full` |
| 3.4 | `task-v2-3-4-books-to-balance` |
| 3.5 | `task-v2-3-5-selective-prover` |
| 3.6 | `task-v2-3-6-proving-time` |
| 4.1 | `task-v2-4-1-threshold-escrow` |
| 4.2 | `task-v2-4-2-member-change` |
| 4.3 | `task-v2-4-3-key-destruction` |
| 4.4 | `task-v2-4-4-release-amendment` |
| 4.5 | `task-v2-4-5-csa-flows` |
| 4.6 | `task-v2-4-6-gmsla-flows` |
| 4.7 | `task-v2-4-7-repo-flows` |
| 4.8 | `task-v2-4-8-triparty-flows` |
| 4.9 | `task-v2-4-9-ccp-flows` |
| 4.10 | `task-v2-4-10-retire-visible-path` |
| 4.11 | `task-v2-4-11-full-mix-throughput` |
