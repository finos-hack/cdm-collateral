# On-chain privacy design: encrypted deal streams with shared-chain evidence and selective proofs

How the collateral prototype protects deal data on its shared Besu network, while keeping the deal record and its
evidence on the shared chain.

| | |
|---|---|
| Status | Draft, 2026-12-05 |
| Open items | Section 16: network rulebook items and conditions before production. |
| Inputs | The prototype's contracts and architecture; `docs/analysis/bank-use-of-besu.md`; `docs/analysis/replay-determinism-review.md` |

**How to read this document.** Statements about the current prototype were read from this repository and name the file they come from. The files
are as of commit `015e613` on `main` (version 1.14 of this document).

Statements about third-party software (Paladin, Canton, proof systems) come from documentation and
search results read on 2026-11-23 and 2026-11-24. None of that software was run for this document.

## 1. Problem

Every participant in the prototype runs its own QBFT validator node (`architecture/README.md`, Besu local network
row). Every participant therefore holds the full chain state. The contracts put counterparty addresses,
amounts and credit events on that chain in clear.

Every contract below is fully visible in the current prototype. That is acceptable while the prototype uses test
data, and holds for each flow until the flow moves to encrypted streams (section 15). Under this design, the metadata
listed in section 12 stays visible to every participant.

Leak inventory (`contracts/contracts/*.sol`, event signatures):

| Contract | What a non-party reads today |
|---|---|
| `MarginCall` | `CallIssued` (from, to, kind, amount), `CallAnswered` (agreed and disputed amounts), proposal and settlement steps |
| `CollateralControl` | `Pledged`, `Transferred` (parties, value), `Enforced`, `ClosedOut` (owed, applied), `InterestStated`, `SettlementNetted` (amounts), substitution and amendment steps |
| `CcpClearing` | `MarginStatementIssued` (member, vm, im), `MemberDefaulted` (defaulter, loss), `WaterfallApplied` (breakdown), `MemberJoined` (share), `PortingRequested` (from, to, payment) |
| `RepoSettlement` | `RepoBooked` (seller, buyer), `DefaultNoticeServed` (both parties), `CloseOutRecorded`, `CloseOutPaid` (amount) |
| `SecuritiesLoan` | `LoanBooked` (lender, borrower), `LoanReturnInstructed` (quantity, collateral amount), `LoanBilled` (amount), `LoanDefaultNoticeServed` |
| `TripartySettlement` | `TermsProposed` (giver, receiver, agent), `Deposited` (token, amount), `RepoRequested` (purchase price), `TradeEndPrepared` (repurchase price) |
| `PortfolioReconciliation` | `SnapshotCommitted` (party, counterparty), `ResultCommitted` (break count) |
| `OracleFeed` | `DefaultPublished(party, inDefault)`: a network-wide flag that a firm is in default. `PricePublished` is market data. |
| `ProvenanceAnchors`, `RecordKeeperRegister`, `TokenizedCollateral` | Asset-level records: token balances and transfers, token documents, record keeper confirmations. Assessed in section 11.6. |

CDM document bodies are already off-chain in the payload store, readable by the call's two counterparties
(`architecture/README.md`, CDM payload store row). The exposure is the on-chain record.

## 2. Requirements

Context: collateral management flows between financial institutions (margin calls, pledges, substitutions, repo,
securities lending, triparty and CCP margin), where the counterparties are competitors, the positions and credit events
are commercially sensitive, and a deal's record has to stand as evidence in a dispute or a default.

### 2.1 Core requirements

| # | Group | Requirement |
|---|---|---|
| R1 | Authorized access | The direct participants in a deal see all of that deal's data. Every role the deal names (custodian, triparty agent, CCP, oracle, record keeper) counts as a participant for now. |
| R2 | Authorized access | An approved third party, for example a regulator, may see part of a deal's data, for example who the parties are. Marked possible. |
| R3 | Authorized access | Every other participant sees none of the deal's data. |
| R9 | Transparency of the data flow | Every network participant can see that a deal step was recorded: the envelope, its hashes and its position in the order. Seeing the flow gives no access to the data. |
| R4 | Immutability of data | A deal's record must not depend on the deal's own two or three parties alone. |
| R10 | Immutability of evidence | The evidence for each step (order, time, proof, consents) is immutable in the same way as the data. |
| R5 | Public logic | Deal logic is public and identified by a hash. Terms and data are encrypted. In this design the hash identifies a release of the deal contracts, the same for every flow, fixed for each deal at opening (section 10). |
| R6 | Keys | Keys are distributed to deal members offline. |
| R7 | Enforcement | First stated as: rules over hidden values are enforced on-chain by zero-knowledge proofs. Relaxed in this design: single encumbrance is enforced on-chain by a proof; every other rule is enforced by every member executing the deal's private EVM, with an explicit acknowledgement. |
| R8 | Scale | The prototype has 47 workflows (`docs/analysis/cdm-workflow-task-map.md`, `README.md`) and four tokenized test assets, tUST, tMMF, tUSD and tAGY (`contracts/scripts/deploy.ts`). The design must carry that number of flows, thousands of rules and asset types in the high hundreds. A circuit per rule or per asset type does not meet this. |

**R3 and R9 together.** A non-participant sees that some deal step happened and can check that it was recorded in
order. It sees no content and cannot identify the parties. This design accepts a visible flow on that basis.
Section 12 lists what the visible flow can still reveal by inference.

### 2.2 Requirements for the collateral context

These follow from the flows in the prototype and from `docs/analysis/bank-use-of-besu.md`.

| # | Requirement | Reason |
|---|---|---|
| R11 | **Single encumbrance.** In flows where the asset stays in the giver's name while it secures the deal (section 11.1), the same lot cannot be encumbered in two deals at once. The shared chain enforces this without revealing the lot, the holder's client or the deals. It relies on the holder of record's committed books being accurate (R19). | Collateral is only worth holding if it is not pledged elsewhere. |
| R12 | **Timeliness.** Within the business deadlines the agreement sets, including same-day margin call and intraday repo and triparty deadlines, a step is recorded, replayed and acknowledged by every member, and on pledge steps the encumbrance proof is produced and verified. The network acknowledgement deadline is shorter than the shortest business deadline of any flow. | Acknowledgement latency (measured in phase 1) and proving time of the encumbrance circuit (measured in phase 3) are the unknowns. |
| R13 | **Credit events stay inside the deal.** Business credit events (margin disputes, default notices, close-out and enforcement) are deal steps that a non-participant cannot tell apart from routine steps. Protocol events (a member's rejection of a replay, a timeout, a ruling) are visible as such; this exposure is accepted (section 12.1). | A visible default signal about a firm can itself cause harm. |
| R14 | **Proof by one party.** A single member can prove a deal's content and history to an arbitrator, court or insolvency practitioner without the cooperation of the other members: it hands over the epoch keys for the business days in question, and the reader checks order against the chain and executes the stream in a private EVM under the deal's logic release. If the member itself cannot act, threshold escrow releases the body key (section 6.1). Whether this evidence is admissible is a legal question outside this design. | Default and insolvency are the cases where the counterparty will not cooperate. |
| R15 | **Independence between deals.** An offline or uncooperative member stalls only the deals it is a member of: their steps wait until the network acknowledgement deadline, then go to a ruling. Members that belong to many deals (holder of record, CCP, triparty agent) and network services (submission nodes, validators, the arbitrator) run with redundancy so that one outage does not stall many deals. A member that withholds acknowledgements or acts in bad faith remains exposed to legal action outside the chain under its agreements and the network rulebook; the signed, ordered record on the chain serves as evidence (R14). | A network-wide stall on one firm's outage is not acceptable in a margin process. |
| R16 | **Change of parties.** Novation, porting, CCP clearing and a change of holder of record change a deal's members by closing its stream and opening a new one. A joining member receives the current state, checkable against the last state commitment, and no earlier keys; earlier history reaches it only if the continuing members hand over epoch keys for specific business days. A leaving member keeps access to the history up to its exit and nothing after. The new stream's header names only the immediately previous stream; earlier streams are reached by following each opening header back in turn (section 13). | These are existing flows (`CcpClearing`, `RepoSettlement`). |
| R17 | **Retention and erasure.** A deal's records stay readable to its members and the regulator for the longest retention period that applies to any member. After it, the deal is made unreadable on the chain by destroying every copy of its keys: in members' HSMs and their duplicates, the escrow shares, the regulator's header key, and any keys released in a dispute. Ciphertext and public metadata stay on the chain permanently, so encryption, including public-key encryption of escrow shares and header keys, must remain secure beyond the retention period, and personal data stays out of envelopes. Members are free to keep their own copies of their deals' data outside the chain under their own retention policies; key destruction does not reach those copies. | Drex was shut down partly over a data-protection conflict (press reports). |
| R18 | **Finality stated precisely.** The design distinguishes three points. Recorded: the envelope is in a QBFT block, which cannot be reorganized. Final on the ledger: every member has acknowledged, or a ruling upheld the step; a Final step is never reversed on the chain, and a correction is a new step. Legally settled: when the agreement, the holder's terms or the law say so, for example on the holder's book entry or the record keeper's confirmation (section 11.6). The design never presents the first two as the third. | BIS Agorá report, cited in `docs/analysis/bank-use-of-besu.md`. |
| R19 | **Link to the real asset.** Every encumbered lot is held by a holder of record that is a member of the deal and acts on its Final steps: the holder node or custodian for bearer tokens, the record keeper for Registered and Claim assets, the triparty agent for triparty. The secured party's control rests on the holder's agreement with the parties and on the holder carrying out Final enforcement steps; a holder that fails to do so faces legal action outside the chain. For bearer tokens, the holder's committed books reconcile with its on-chain omnibus balance (section 11.7). | A pledge record with no control over the asset has no value as collateral. |

### 2.3 How the design meets each requirement

"Phase" is the prototype phase that first shows the requirement running
(section 15).

| Req. | Requirement | What the design does | Sections | Phase |
|---|---|---|---|---|
| R1 | Members see all | Deal root key exchanged offline among all members; header and body keys derived from it. Every role the deal names is a member. | 5, 6 | 1 |
| R2 | Regulator sees part | Header key delivered encrypted to the regulator's public key in each opening envelope. The header holds parties, agreement type, CDM event type and date, and the previous stream. | 5, 13 | 2 |
| R3 | Others see no data | Header and body encrypted; random stream identifier; submission through designated nodes from a fresh account per stream; tokens held in holder omnibus accounts; the oracle's default flag moved into deal streams. | 5, 9, 11.6, 12, 12.2 | 1 |
| R9 | Flow visible to all | Envelopes, hash chain and acknowledgements are on every validator in clear. The metadata this exposes is listed in section 12. | 4, 5, 8, 12, 12.1 | 1 |
| R4 | Record beyond the deal's parties | Every QBFT validator stores every envelope; at least one validator is party to no deal. | 4, 8, 16.3 | 1 |
| R10 | Evidence beyond the deal's parties | Order, hash chain, signed acknowledgements, proofs and rulings are on the chain. | 7, 8, 13 | 1 |
| R5 | Public logic | Deal contracts published as a logic release: tag, commit, compiler settings, bytecode hashes, release hash, SLSA provenance. Each deal fixes its release at opening; one release hash covers all flows. Signed reference datasets. | 10.1, 10.2, 10.5 | 1 |
| R6 | Keys distributed offline | Root key exchanged at agreement signing. Body key wrapped by an HSM key-encryption key; one-business-day epoch keys derived in the HSM with HKDF. Duplicate HSM for own loss; 2-of-3 escrow for third parties. | 6, 6.1 | 1; escrow 3 |
| R7 | Enforcement (as relaxed) | Single encumbrance enforced on-chain by a proof and the nullifier set. Every other rule enforced by every member executing the deal's private EVM and acknowledging the same state commitment. | 7, 10.3, 10.7, 11 | 1 |
| R8 | Scale | Rules stay in the existing Solidity contracts, run per deal in a private EVM; one fixed circuit independent of flow and asset type. | 10, 11 | 4 |
| R11 | Single encumbrance | Holder of record derives each lot's nullifier and commits its inventory daily; lot lifecycle (split, retire and renumber, substitution, enforcement); title-transfer flows exempt; decommission records in the encrypted body; append-only nullifier set, Merkle root for production. | 11.1 to 11.5 | 1 |
| R12 | Timeliness | One network acknowledgement deadline, shorter than the shortest business deadline; only pledges carry a proof. Acknowledgement latency and proving time are measured. | 7, 8, 12.1, 16.3 | 1 |
| R13 | Credit events stay inside the deal | Disputes, default notices, close-out and enforcement are ordinary encrypted steps; enforcement is a book entry at the holder. Protocol events (rejection, timeout, ruling) stay visible, an accepted exposure. | 11.6, 12, 12.1 | 1 |
| R14 | Proof by one party | A member regenerates epoch keys for the disputed days in its HSM; the reader executes the stream in the private EVM under the deal's release; escrow if the member cannot act. | 6, 6.1, 13 | 2; escrow 3 |
| R15 | Independence between deals | A member stalls only its own deals; timeout leads to a ruling; redundancy for shared members and network services; legal action outside the chain for bad faith. | 7, 8, 12.2, 16.3 | 1 |
| R16 | Change of parties | Stream closed and reopened under a new root key; the joining member checks state and salt against the last commitment; the opening header names only the previous stream, and earlier streams are followed back in turn. | 5, 6, 13 | 3 |
| R17 | Retention and erasure | Readable for the longest retention period of any member; erasure by destroying every copy of the keys; post-quantum or hybrid public-key encryption; members' own copies outside the chain are theirs. | 6, 6.1, 14 | 3 |
| R18 | Finality stated precisely | Three points: recorded, final on the ledger, legally settled. | 7, 8, 11.6 | 1 |
| R19 | Link to the real asset | Holder of record per asset type, a member of the deal acting on Final steps; control under its agreement with the parties; books reconciled with the on-chain omnibus balance. | 11, 11.6, 11.7 | 1 |

## 3. Why existing solutions do not fully fit

No existing solution was run for this document. The assessments below rest on documentation, on
`docs/analysis/bank-use-of-besu.md` and on this repository. Each "does not meet" is a statement about the
requirements in section 2. Several of these solutions meet a narrower set of requirements
better than this design does; section 3.7 states where.

### 3.1 Fit against the requirements

Legend: **Yes** meets it; **Part** meets it with a stated limit; **Conditional** meets it in a specific deployment
configuration (section 3.3); **No** does not meet it; **n/a** the solution takes a
different approach to the same concern.

| Requirement | Besu private transactions (Tessera) | Paladin: Pente with Noto or Zeto | Canton | Avalanche L1 per deal | Besu network per deal | Field measures on today's contracts | This design |
|---|---|---|---|---|---|---|---|
| R1 members see all | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| R2 regulator sees part | No | Part | Yes | No | No | Part | Yes |
| R3 others see no data | Yes | Yes | Yes | Yes | Yes | No | Yes |
| R9 the flow is visible to all | Part | Yes | **No** | No | No | Yes | Yes |
| R4 record held beyond the deal's parties | Part | Part | **Conditional** | **No** | **No** | Yes | Yes |
| R10 evidence held beyond the deal's parties | Part | Yes | Conditional | No | No | Yes | Yes |
| R5 public logic | No | No | No | Part | Part | Yes | Yes |
| R6 keys distributed offline | n/a | n/a | n/a | n/a | n/a | Part | Yes |
| R7 rules over hidden values enforced on-chain | No | Part | No | n/a | n/a | No | Part: single encumbrance only |
| R8 scale of flows, rules, asset types | Yes | Yes | Yes | Part | Part | Yes | Yes: rules stay in the existing contracts, run per deal |
| R11 single encumbrance, hidden | No | Part | Yes | No | No | No | Yes |
| Maturity | Deprecated | Pre-version 1 | In production use elsewhere | In production use (permissioned L1s) | Available | Available | New design |

### 3.2 Where each solution keeps the deal record

R4 and R10 depend on which nodes hold a deal's record. The three candidates differ on exactly this point.

```mermaid
flowchart TB
  subgraph canton["Canton"]
    direction TB
    CA["Party A node<br/>deal contracts in clear"]
    CB["Party B node<br/>deal contracts in clear"]
    CS["Synchronizer, one operator or a BFT set<br/>encrypted messages, signed confirmations, order<br/>retention set by its operators"]
    CO["Other participants<br/>nothing"]
    CA --- CS
    CB --- CS
  end
  subgraph paladin["Paladin on Besu"]
    direction TB
    PA["Member A<br/>deal state in clear"]
    PB["Member B<br/>deal state in clear"]
    PV["All validators<br/>commitments and signatures"]
    PA --- PV
    PB --- PV
  end
  subgraph design["This design"]
    direction TB
    DA["Member A<br/>keys"]
    DB["Member B<br/>keys"]
    DV["All validators<br/>ciphertext, commitments,<br/>proofs, signatures"]
    DA --- DV
    DB --- DV
  end
```

### 3.3 Canton

What it does well: Canton sends each part of a transaction only to the parties entitled to it, and a participant
that is not involved does not learn that the transaction happened (Canton documentation). Regulator access is
declared in the contract. It is the closest fit to R1, R2 and R3, and it is used in production for related use cases.

Why it does not fully fit:

- **The record beyond the deal's parties depends on how the synchronizer is run (R4, R10).** Canton has no chain that
  every participant copies. A two-party deal's contracts are stored in clear on the two parties' own nodes only. The
  synchronizer holds the rest of the record. Read from Canton documentation on 2026-11-24:
  - each confirming participant sends a cryptographically signed approval or rejection through the sequencer, so the
    signed confirmations are part of the sequenced history;
  - the Daml architecture FAQ states that ledger data lives on the participant nodes and on the sequencer backend,
    and a participant can replay missing data from the synchronizer;
  - the sequencer can run as a Byzantine fault tolerant set across several operators (the Global Synchronizer runs
    this way);
  - pruning is a schedule each operator sets; it is not mandatory.

  A Canton deployment whose synchronizer is run by several operators independent of the deals, with history retained
  for the required period, therefore holds an ordered, signed, encrypted record outside the deal's parties. On the
  documentation that configuration meets R4 and R10. A single-operator synchronizer, or one that prunes early, does
  not. The objection that a two-node record returns to one party's word against the other's applies to the
  parties' own stores and to those weaker configurations. It does not hold against the retained, multi-operator configuration.

  Not verified by test: that one party, with its own keys and the retained sequencer history, can prove a deal's
  content and order to a third party (R14); and how participant key rotation affects that.
- **No visible flow (R9).** Hiding the existence of a transaction from non-participants is a design goal of Canton. It
  is the opposite of transparency of the data flow.
- **Logic is not public to the network (R5).** Each participant installs the Daml package on its own node. A
  non-participant cannot see or check which logic a deal ran.
- **Enforcement is by the deal's parties (R7).** The parties' nodes validate each step. No node outside the deal
  checks a rule. This design, with R7 relaxed, has the same property for every rule
  except single encumbrance.
- **Different stack.** The prototype's logic is Solidity on Besu with CDM in Java. Canton needs the deal logic
  written in Daml.
- **Single maintainer.** The open-source edition is Apache 2.0 and Digital Asset maintains it. Which enterprise
  features are in the open-source edition today was not verified.

### 3.4 Paladin (Pente privacy groups with Noto or Zeto tokens)

What it does well: it runs on unmodified Besu. Pente runs the Besu EVM as a library inside the Paladin runtime;
group members re-execute each transaction and sign only if the result matches, and the shared chain records salted
commitments and the members' signatures. That covers R1, R3, R9 and R10. This design takes the same execution model
for its deal logic (section 10.3). Zeto provides confidential tokens with zero-knowledge proofs.

Why it does not fully fit:

- **Deal data is held only by the members (R4).** Transactions and state travel between members off-chain; the
  shared chain holds commitments, not an encrypted copy. If the members lose or alter their copies, the commitment
  shows a mismatch and cannot restore the content, and the documentation describes no recovery for a member that
  missed data. SUERF Policy Note 420 names off-chain state management as the main open issue. This design posts every
  transaction, encrypted, on the shared chain for that reason.
- **Logic is private to the group (R5).** The contract is deployed inside the privacy group. Non-members cannot see
  or check it. In this design the release hash is public and the release is published (section 10.1).
- **Rules are enforced by member endorsement (R7).** Validators verify signatures and state transitions between
  commitments. They do not verify that a value rule held. Zeto's proofs cover token transfers with fixed circuits and
  do not cover deal rules. This design, with R7 relaxed, enforces deal rules the same way.
- **The rest of this design is not in Pente:** acknowledgement deadlines and rulings, the regulator's header key,
  epoch keys and escrow, and the encumbrance proof. Using the Paladin runtime would mean adapting it to all of these;
  this design uses the Besu EVM library directly.
- **Regulator sees all or nothing (R2).** A group member sees all of the group's data and has to endorse. A partial
  view needs application code.
- **Membership is fixed at group creation.** A change of parties needs a new group and a state migration (R16).
- **Noto's notary sees every transfer of its token**, across deals it is not part of.
- **Maturity.** The LF Decentralized Trust 2026 annual review lists releases 0.14 to 0.16 and work toward a version 1
  in 2026. No version 1 release was found in a search on 2026-11-24; the release list itself was not checked. All
  listed maintainers are from one company.

### 3.5 Besu private transactions (Tessera)

Besu's own private transactions sent payloads between selected nodes through Tessera and recorded a marker on the
shared chain. The Besu maintainers announced the end of Tessera support in September 2024 and the Besu documentation
marks the feature deprecated, and the Besu version the prototype uses has no private transactions. A deprecated component cannot carry a new design.

### 3.6 A Besu network per deal, and field measures on the current contracts

- **Network per deal or per relationship.** Meets R1 and R3 by separation. Its validators are the deal's two or three
  parties, so it fails R4 and R10, and nobody outside sees the flow
  (R9). Assets moving between networks need a bridge. Brazil's central bank judged separate networks to add
  complexity and interoperability risk (Drex phase 1 report).
- **Field measures:** dropping or hashing fields, per-agreement addresses, commitments with off-chain
  reveal, field encryption. They keep R4, R5, R9 and R10 because everything stays on the shared chain. They do not
  meet R3: token transfers, funding flows and the public default flag still expose amounts or relink parties. This
  design uses all four as components.
- **Privacy add-ons tested in Drex** (Anonymous Zether, Starlight, Rayls). Brazil's central bank reported that none
  met its needs; a recurring reason was that the authority could not see or act on hidden transactions (R2). They
  were not assessed further here.

### 3.7 What this design gives up in exchange

- **Canton can meet R4.** With a retained, multi-operator synchronizer (section 3.3), the case for this design over
  Canton does not rest on immutability. It rests on a flow visible to all participants (R9), history held by every
  validator, and continued use of the existing Besu network, Solidity contracts and CDM Java service.
- **Canton hides more.** Under Canton a non-participant does not learn that a deal step happened. Under this design
  it does, by requirement (R9), and can draw inferences from timing and volume (section 12).
- **Paladin and Canton exist.** Both have running code, documentation and users. This design is a new protocol that
  the project would own (section 14).
- **Rules are enforced by the deal's members, as in Paladin and Canton.** Only single encumbrance is enforced
  on-chain by a proof (section 11).
- **Canton prevents double pledging without a circuit.** This design needs a custom circuit, a nullifier set and the
  lot lifecycle of section 11.2.
- **A new key scheme.** Canton and Paladin handle key distribution themselves. This design needs the scheme in
  section 6 and the operations around it.

### 3.8 Avalanche L1s

Avalanche L1s, called subnets before the Etna upgrade of December 2024, are chains with their own validator set,
permissioned or open. Institutions use them: Avalanche Evergreen networks such as Spruce, where Citi tested the
tokenization and transfer of a private equity fund, and a permissioned L1 used by J.P. Morgan's Kinexys. They can
serve this design in two ways.

**One L1 per deal.** Each deal runs on its own L1 whose validators are the deal's members.

| For | Against |
|---|---|
| Members see everything and nobody else sees the deal's state (R1, R3) | The record depends on the deal's two or three members alone (R4, R10); adding independent validators lets them read the state in clear, since an L1's contract state is no more private than Besu's |
| Deal logic runs on-chain in the L1's EVM, visible to its validators | Thousands of chains to run; on the public Avalanche network each L1 validator pays a continuous fee (about 1.3 AVAX a month), and registering a new L1 is a public event that marks each new deal |
| Avalanche's cross-chain messaging connects L1s | Collateral held in shared inventories must cross chains to be pledged, and single encumbrance across chains (R11) needs a bridge |
| | A regulator sees all of a deal or none of it (R2); the flow is invisible to everyone else (R9) |

This is the per-deal network of section 3.6 on a different chain, and it fails R4 and R10 for the same reason.

**One permissioned L1 for the whole network**, in place of the Besu network. This is a choice of base chain, not of
privacy design: every validator still sees all contract state, so the envelope log, the private EVM per deal and the
encumbrance proof would carry over unchanged.

| For | Against |
|---|---|
| Access to an ecosystem where tokenized funds already exist, and to the institutional precedents above | The prototype, its tooling and the analysis in `docs/analysis/bank-use-of-besu.md` are built on Besu |
| Cross-chain messaging to other Avalanche L1s | A dependency on AVAX fees unless the network runs fully private |

The design stays on Besu; an Avalanche L1 is a compatible base chain for it.

**Encrypted tokens (eERC).** Avalanche's encrypted ERC standard keeps token balances and transfer amounts encrypted
with zero-knowledge proofs, while senders, receivers and timestamps stay public; a transfer costs about 947,000 gas,
about 15 times an ERC-20 transfer. It corresponds to the deferred confidential-token option (section 11, A2). On its
own it does not meet R3, because the parties are visible; the omnibus model (section 11.6) hides more.

## 4. Design summary

The shared Besu chain stops executing deal logic on clear data. It does three things:

1. **Orders and stores** one encrypted envelope per deal step on every validator (R4, R9, R10).
2. **Records acknowledgements.** Every other member executes the step and posts an explicit acknowledgement. A step is
   final only when every member has acknowledged it. Silence never counts as acceptance.
3. **Verifies one small proof** on steps that encumber an asset lot, and rejects a lot that is already encumbered
   (R11).

Deal members hold the keys, received offline (R6). Each member runs a private EVM for each of its deals, holding the
deal's state. The deal's contracts are the existing Solidity contracts, fixed for the deal at opening (section 10). A
member's service reads envelopes from the chain, decrypts each step's transaction, executes it and acknowledges. A
regulator holds a key that opens only the header section of each envelope (R2).

Terms used below:

- **Deal stream**: the ordered sequence of envelopes for one deal, identified by a random stream identifier.
- **Envelope**: one on-chain record for one deal step.
- **Private EVM**: an EVM instance a member runs for one deal, holding that deal's contracts and state.
- **State commitment**: a salted hash of the deal's private state root after a step.
- **Acknowledgement**: a member's signature stating that its own execution of the step produced the same state
  commitment.
- **Logic release**: the published set of deal contracts for all flows, identified by one hash.

### 4.1 Architecture overview

```mermaid
flowchart TB
  subgraph P["1. Deal participants: one node each, keys in an HSM"]
    direction LR
    MA["Member bank A<br/>CDM service, private EVMs X and Y,<br/>gateway, selective prover<br/>keys: deal root, header, body and epoch, signing"]
    MB["Member bank B<br/>CDM service, private EVM X,<br/>gateway, selective prover<br/>keys: deal root, header, body and epoch, signing"]
    HR["Holder of record<br/>private EVMs X and Y, books,<br/>inventory commitment, nullifiers<br/>keys: deal root, header, body and epoch, signing"]
    OR["Oracle<br/>signed reference data,<br/>private EVM Y<br/>keys: deal root, header, body and epoch, signing"]
  end
  subgraph E["2. Private EVMs, one per deal, run on every member's node"]
    direction LR
    DX["Deal X private EVM<br/>agreed contracts and private state<br/>members: bank A, bank B, holder<br/>encrypted with deal X keys"]
    DY["Deal Y private EVM<br/>agreed contracts and private state<br/>members: bank A, holder, oracle<br/>encrypted with deal Y keys"]
  end
  subgraph S["3. Submission nodes: party to no deal, fresh account per stream, rotation"]
    direction LR
    S1["Submission node 1<br/>market operator"]
    S2["Submission node 2<br/>independent operator"]
  end
  subgraph C["4. Shared Besu network: QBFT validators, one instance of each contract"]
    direction TB
    EL["Envelope log<br/>stream X: encrypted steps and acknowledgements<br/>stream Y: encrypted steps and acknowledgements"]
    subgraph CT[" "]
      direction LR
      PV["Proof verifier"]
      NS["Nullifier set"]
      IC["Inventory commitments"]
      ER["Escrow release record"]
      LR["Logic registry"]
      RD["Reference data registry"]
      TC["TokenizedCollateral"]
      PA["ProvenanceAnchors"]
      OF["OracleFeed"]
    end
  end
  subgraph O["5. Outside the chain"]
    direction LR
    REG["Regulator<br/>header key"]
    ARB["Arbitrator<br/>network arbitrator key"]
    ESC["Escrow holders<br/>2-of-3 shares of each body key"]
    REL["Logic releases<br/>GitHub, SLSA"]
    OFF["Offline key exchange<br/>deal root key"]
  end
  P --- E
  E -- "steps, acknowledgements" --> S
  S -- "transactions" --> EL
  EL -- "ordered envelopes" --> E
  C -- "headers to the regulator, full stream to the arbitrator" --> O
  REL -. "release hashes" .-> LR
```

Keys, as in section 6: the deal root key is exchanged offline among all members; the header key opens headers for the
members and the regulator; the body key stays in each member's HSM and yields one epoch key per business day for the
members; per-deal signing keys sign steps and acknowledgements; the network arbitrator key signs rulings; escrow
holders keep 2-of-3 shares of each body key.

| Component | Role | Section |
|---|---|---|
| Member node | CDM service that builds and validates documents; one private EVM per deal; HSM holding the deal keys; ledger gateway; selective prover for pledges | 6, 10 |
| Private EVM per deal | Holds one deal's agreed contracts and private state; every member of the deal runs one and executes each step carried in the deal's stream on the envelope log | 10 |
| Holder of record | A member of every deal that moves its assets; keeps the books behind its omnibus account; publishes the daily inventory commitment; derives nullifiers | 11 |
| Oracle | Publishes signed reference data; posts default notices into the deals it is a member of | 10.5, 12 |
| Submission nodes | Accept members' transactions and send them from a fresh account per stream; batch acknowledgements | 12.2, 8.5 |
| Member gateway | The member's only connection to the chain: sends opaque envelopes and acknowledgements through submission nodes from a fresh account per stream, follows the member's streams, calls time-outs; holds no deal keys | 9 |
| Envelope log | Orders each deal's steps, records acknowledgements, enforces deadlines, accepts rulings | 8 |
| Proof verifier, nullifier set, inventory commitments | Single encumbrance without revealing the lot | 11 |
| Logic registry, reference data registry | Published logic releases; hashes of signed datasets | 10.1, 10.5 |
| TokenizedCollateral, ProvenanceAnchors, OracleFeed | Omnibus token balances; asset documents; public prices | 11.6 |
| Escrow release record | A hash naming each recovery from escrow | 6.1 |
| Regulator, arbitrator, escrow holders | Header key; network arbitrator key; shares of each body key | 6.1, 13 |
| Offline key exchange | Deal root key, exchanged at agreement signing | 6 |

## 5. Envelope

Every validator stores every field. Only the fields marked public are readable without a key.

```mermaid
flowchart LR
  subgraph env["Envelope"]
    direction TB
    subgraph body["Body ciphertext, epoch key"]
      B0["EVM transaction for the deal contracts"]
      B1["CDM event document"]
      B2["amounts, assets, state detail"]
      B3["salt of the state commitment"]
    end
    subgraph hdr["Header ciphertext, header key"]
      H1["party identifiers"]
      H2["agreement type"]
      H3["CDM event type and date"]
      H4["previous streamId, opening envelope only"]
    end
    subgraph pub["Public fields"]
      S["streamId, random"]
      Q["sequence number"]
      EP["epoch number, business date"]
      P["hash of previous envelope"]
      L["logic release hash, opening and amendment only"]
      C["new state commitment"]
      T["reference data commitments used"]
      N["encumbrance nullifier and proof, on encumbrance steps"]
      G["submitter signature"]
    end
  end
  ACK["Acknowledgements<br/>one per other member<br/>posted after execution"]
  env --> ACK
```

Rules for the fields:

- `streamId` is random and agreed offline. It is not derived from the parties.
- The opening envelope also carries the header key encrypted to the regulator's public key (section 13).
- The state commitment is an opaque salted hash. No lifecycle label is public.
- **The logic release hash appears only in opening and amendment envelopes.** It is fixed for the stream until every
  member signs an amendment (section 10.2). One release covers all flows, so it does not reveal which kind of flow a
  stream runs.
- Envelopes are padded to fixed size classes.

## 6. Keys

R6 sets offline distribution of the deal root key. Epochs are one business day, and the body key is used only inside
a hardware security module.

```mermaid
flowchart TD
  RK["Deal root key<br/>exchanged offline at agreement signing"]
  HK["Header key"]
  BK["Body key<br/>stored wrapped, used only inside the member HSM"]
  KEK["Key-encryption key<br/>created in the member HSM, never exported"]
  E1["Epoch key for business day n<br/>derived inside the HSM"]
  SK["Per-deal signing keys<br/>one pair per member"]
  REG["Regulator"]
  MEM["Member online systems<br/>current epoch key only"]
  ESC["Threshold escrow<br/>shares of the body key"]
  ARB["Arbitrator, on dispute"]

  RK --> HK
  RK --> BK
  KEK -. "wraps" .-> BK
  RK --> SK
  BK --> E1
  HK --> REG
  E1 --> MEM
  BK -. "split into shares" .-> ESC
  E1 -. "epoch keys for the disputed period,<br/>released by one member" .-> ARB
```

- **Header and body keys are separate.** The regulator receives the header key only (R2).
- **The body key is held wrapped and used only inside a hardware security module (HSM).** Each member's HSM creates
  a key-encryption key that it never exports. The body key is stored only encrypted under that key, so the wrapped
  copy can be backed up and replicated as ordinary data. The body key is in clear only inside the HSM, for the
  duration of one derivation.
- **One epoch is one business day.** The epoch number is the business date under the calendar named in the opening
  envelope, carried in each envelope's public fields so that a reader knows which key to use. The business date is
  already visible from the block timestamp, so the field adds no exposure.
- **Epoch keys are derived from the body key, not from each other.** Epoch key for day n = HKDF(body key, streamId,
  n). The member's system passes the wrapped body key and n to the HSM, which unwraps the body key internally and
  returns only the epoch key. HKDF derivation from a non-exportable key is part of the standard HSM interface
  (PKCS#11 version 3). Member online systems hold the current day's epoch key only.
- **What a leak exposes.** A leaked epoch key exposes one business day of that deal. Deriving each epoch from the
  previous one would have exposed every later day, which is why it is not used. A leaked wrapped body key exposes
  nothing without the HSM. A body key extracted from an HSM exposes the whole deal.
- **Earlier epoch keys are regenerated, not stored.** Any past day's key can be derived again from the body key.
- **Proof by one party (R14).** A member's HSM regenerates the epoch keys for the business days in dispute, and the
  member gives those keys to the arbitrator. The current epoch key alone does not open earlier periods.
- **Escrow covers third-party access only.** A member's own key loss is handled by a duplicate HSM (section 6.1).
  Threshold escrow exists for the case where someone other than the member needs the records. Its holders,
  threshold and release conditions are in section 6.1.
- **Per-deal signing keys.** Submitter signatures and acknowledgements use key pairs created for the deal. The
  opening envelope commits to the set of public keys. The keys do not identify the institution to an outsider.
- **Member change (R16).** Novation or porting closes the stream and opens a new one with a new root key exchanged
  offline. The continuing members give the new member the current state and its salt. The new member checks that
  they hash to the last state commitment on-chain. It receives no earlier keys, so earlier envelopes stay unreadable
  to it. The new stream's opening header names the immediately previous stream, so the regulator can follow a
  deal's history back one stream at a time (section 13).
- **Loss.** A member that loses its data recovers it from the chain with its keys. A member that loses an HSM uses
  its duplicate (section 6.1).

Member change, step by step:

```mermaid
sequenceDiagram
  autonumber
  participant M as Continuing members
  participant N as New member
  participant C as Shared chain
  M->>C: Closing envelope of the old stream
  M-->>N: New root key, exchanged offline
  M->>N: Current deal state and its salt
  N->>C: Read the last state commitment of the old stream
  N->>N: Check that the state and salt hash to that commitment
  M->>C: Opening envelope of the new stream
  N->>C: Acknowledgement
```

### 6.1 Recovery and escrow



| Need | This design | How Canton handles the same need |
|---|---|---|
| **A member loses its own keys** (HSM failure, site loss) | Each member runs a second HSM, or an HSM cluster, holding the same key-encryption key. The wrapped body keys are backed up as ordinary data. No third party is involved. | Node keys are wrapped by, or held in, a key management service. A database backup can be restored only with the same wrapper keys; Canton states that deleting them makes the backup unusable. Canton supports duplicating keys for high availability, and a restored node replays missing messages from the synchronizer if they have not been pruned. |
| **Someone other than the member needs the records** (insolvency administrator, court) | Threshold escrow of the body key (below). Holders see nothing until a release condition is met. | No protocol mechanism. The administrator takes over the member's node and database, or the party is hosted from the start on an additional node with observation permission, which then holds a full copy of every contract. That gives a third party continuous visibility, which the visibility rule (R3) does not allow. |
| **The member's identity key** | Per-deal signing keys created for each deal (section 6). | The namespace root key can be kept offline and air-gapped, delegating to an online intermediate key. |

Escrow, as agreed:

- **Holders:** three. The market operator, an independent trust company, and a second independent party. Deal
  counterparties are excluded, because two of them could combine shares against the third. The regulator is not a
  holder, so that escrow is never a route for the regulator to read deal bodies.
- **Threshold:** 2 of 3. No single holder can recover a key; one holder can be unavailable without blocking
  recovery.
- **Split:** the body key is split with Shamir secret sharing inside the member's HSM at deal opening. Each share is
  encrypted to its holder's public key before it leaves the HSM, so the body key never exists in one piece outside
  an HSM.
- **Release conditions:** only (a) a court order, (b) a request from the member's insolvency administrator, or (c) a
  signed request from the member, confirmed by two holders through a separate channel. A member's own HSM failure is
  not a release condition; the duplicate HSM covers it.
- **Release record:** every release is recorded on-chain as a hash naming the stream and the condition, so deal
  members can see that a recovery happened.

Canton sources: key management service configuration and backup (https://docs.canton.network/global-synchronizer/production-operations/kms-operations),
security and key duplication (https://docs.digitalasset.com/operate/3.4/explanations/security.html), multi-hosting
(https://docs.canton.network/appdev/deep-dives/multi-hosting), offline root namespace key
(https://docs.digitalasset.com/operate/3.3/howtos/secure/keys/namespace_key.html). Read 2026-11-24; Canton was not run.

## 7. Step lifecycle

```mermaid
sequenceDiagram
  autonumber
  participant A as Member A service
  participant C as Envelope log contract
  participant V as Validators
  participant B as Member B service
  participant U as Holder of record
  participant R as Regulator

  A->>A: Build the step's transaction and CDM documents; execute it in the deal's private EVM
  A->>A: Compute new state commitment
  opt Step encumbers an asset lot
    A->>A: Produce encumbrance proof and nullifier
  end
  A->>C: Submit encrypted envelope
  C->>C: Check sequence, previous hash, signature, reference datasets
  C->>C: On encumbrance steps: verify proof, check nullifier unused
  C->>V: Envelope ordered in a QBFT block
  V-->>B: Envelope
  V-->>U: Envelope
  B->>B: Decrypt and execute in its own private EVM for the deal
  U->>U: Decrypt and execute in its own private EVM for the deal
  B->>C: Acknowledgement
  U->>C: Acknowledgement
  C->>C: All members acknowledged: mark step final
  V-->>R: Regulator decrypts header only
```

```mermaid
stateDiagram-v2
  [*] --> Submitted
  Submitted --> Rejected: sequence, signature, proof or nullifier check fails
  Submitted --> Recorded: contract checks pass
  Recorded --> Final: every other member has acknowledged
  Recorded --> Contested: a member posts a rejection
  Recorded --> TimedOut: acknowledgement deadline passes
  Contested --> Final: ruling envelope upholds the step
  Contested --> Voided: ruling envelope voids the step
  TimedOut --> Final: late acknowledgement accepted by ruling
  TimedOut --> Voided: ruling envelope voids the step
  Rejected --> [*]
  Final --> [*]
  Voided --> [*]
```

Rules:

- **Explicit acknowledgement on every step.** Every member other than the submitter posts an acknowledgement
  for every envelope. An acknowledgement states one thing: "my execution of this envelope produced this state
  commitment". Silence is never acceptance.
- **Acknowledgement is not business consent.** Agreeing to a called amount, accepting a substitution or answering a
  dispute are steps of the deal logic. Each is its own envelope, submitted by the consenting member, and
  acknowledged by the others.
- **A rejection** is a signed statement that the member's execution produced a different result. It moves the step to
  Contested and to the dispute path (section 13).
- **One step at a time per stream.** The contract accepts the next sequence number only after the previous step is
  Final or Voided. If two members submit the same sequence number, the first ordered is accepted and the other is
  rejected and retried.
- **Deadlines.** The acknowledgement deadline is one network-wide number of blocks, held by the envelope log
  contract and set in the network rulebook (section 16.2). No stream carries its own value (section 12.1). An
  unresponsive member stalls only the streams it belongs to (R15).

The envelope log contract that carries out these rules is specified in section 8.

What enforces what:

| Check | Enforced by | Needs plaintext |
|---|---|---|
| Step order, no insertion or removal | Envelope log contract, hash chain | No |
| The deal runs the logic its members agreed | Release hash fixed at opening; amendment needs every member | No |
| An asset lot is not encumbered twice | Encumbrance proof, nullifier set | No |
| Every business rule | Each member's execution in its private EVM, shown by its acknowledgement | Yes, members only |
| Business consent | The consenting member's own envelope | Yes, members only |
| Response deadlines | Envelope log contract, block count | No |

No node outside the deal checks a CDM rule. All of a deal's members acting together, including the custodian, could
record a step that breaks a rule. Canton and Paladin have the same property. Block finality under QBFT is ledger
finality; it is not legal settlement finality (`docs/analysis/bank-use-of-besu.md`).

## 8. Envelope log contract

The envelope log contract is the one on-chain component that every deal uses. It orders each deal's steps, records
acknowledgements, decides when a step is final, enforces the acknowledgement deadline and accepts rulings. It never
sees plaintext and knows nothing about CDM or collateral: it handles stream identifiers, sequence numbers, hashes,
signatures, block numbers and step states only. A fault in it affects every deal on the network, so it is kept as
small as the design allows.

### 8.1 What it stores

The envelopes themselves are carried in transaction call data, which every validator keeps in its block history. The
contract stores only what it needs for its checks.

| Scope | Stored |
|---|---|
| Per stream | Stream identifier; the members' per-deal signing public keys, fixed at opening; logic release hash and EVM rule set; sequence number of the latest step; hash of the latest envelope; state of the latest step; the block at which its acknowledgement deadline passes; which members have acknowledged it; whether the stream is closed |
| Network-wide | `ackDeadlineBlocks`; `arbitratorKey`; the addresses of the logic registry, the reference data registry, the proof verifier, the nullifier set and the inventory commitments |

Every validator must keep full block history, since the call data is the only copy of each envelope on the chain.

### 8.2 Functions

| Function | Called by | Checks | Effect |
|---|---|---|---|
| `openStream` | Any account (a fresh account per stream, section 12.2) | The stream identifier is unused; the opening envelope is signed by every member key it lists; the logic release is registered; a regulator header-key field is present | Stream opened with its member keys, logic release and EVM rule set; step 0 Recorded |
| `submitEnvelope` | Any account, carrying a member's signature | The stream is open; the previous step is Final or Voided; the sequence number is the next one; the previous-envelope hash matches; the signature verifies against a member key; the reference datasets are registered and active; on an amendment step, every member has signed and the new release is registered; the epoch number is not later than the block's business date. On pledge steps: the proof verifies against the current or previous inventory commitment, and the nullifier is not in the set | Step Recorded; deadline set to the current block plus `ackDeadlineBlocks`; on pledge steps the nullifier is inserted |
| `acknowledge` | Any account, carrying a member's signature | The step is Recorded and its deadline has not passed; the signer is a member other than the submitter and has not acknowledged it yet; the state commitment matches the recorded one | Acknowledgement recorded; when every other member has acknowledged, the step is Final |
| `reject` | Any account, carrying a member's signature | The step is Recorded; the signer is a member other than the submitter | Step Contested |
| `markTimedOut` | Any account | The step is Recorded and its deadline has passed | Step TimedOut |
| `submitRuling` | Any account, carrying the arbitrator's signature | The step is Contested or TimedOut; the signature verifies against `arbitratorKey` | Step Final or Voided, as the ruling says |
| `closeStream` | Any account, carrying every member's signature | The latest step is Final or Voided | Stream closed; no further steps accepted |

A contract cannot act on its own, so a passed deadline takes effect only when someone calls `markTimedOut`. Any
member, or the arbitrator, has reason to.

The logic registry, the reference data registry, the inventory commitments with their books-to-balance proof
(section 11.7), the nullifier set and the escrow release record are separate contracts. The envelope log reads them
and, on pledge steps, writes to the nullifier set; it does not manage them.

### 8.3 Events

`StreamOpened`, `EnvelopeRecorded` (stream, sequence number, envelope hash), `Acknowledged` (stream, sequence number,
member index), `StepFinal`, `StepContested`, `StepTimedOut`, `StepRuled` (outcome), `StreamClosed` and
`NullifierInserted`. Member services follow their streams from these events. Several of them show the type of a step
to any reader (section 12.1).

### 8.4 What it checks and what it leaves to others

| Checked by the contract | Left to others |
|---|---|
| Order and the hash chain of each stream | That a step obeys the business rules: the other members' execution in their private EVMs |
| That a submission, acknowledgement or rejection is signed by a member of the stream | That the CDM documents are valid: each member's CDM service |
| That the logic release is registered and fixed for the stream, and that reference datasets are registered and active | That the ciphertexts decrypt, and that the state commitment is correct: the members' execution |
| The acknowledgement deadline, and the TimedOut state | That the regulator's encrypted header key is valid: the regulator's monitoring (section 13) |
| That a ruling is signed with the arbitrator key | What the ruling decides: the arbitrator |
| On pledge steps, the proof and that the nullifier is unused | That the holder's books match the real asset: the books-to-balance proof and the holder's agreement (section 11.7) |
| When a step is Final | When a step is legally settled (R18) |

### 8.5 Load and scale

**One contract does not limit throughput.** The EVM processes the transactions of a block one after another; a
transaction to a shared contract costs the same gas and time as one to a contract of its own. Each stream has its own
storage slots, and the contract keeps no network-wide counter or list that every step updates, so steps of different
deals never write the same storage. The only shared write is the nullifier set, a lookup keyed by nullifier, touched
by pledge steps only. State grows with the number of streams, not steps: a step overwrites its stream's few slots, and
the envelopes sit in block history.

**The limit is the chain's sustained throughput.** Each step costs one envelope transaction and one acknowledgement
transaction per other member:

transactions per day = active deals × steps per deal per day × members per deal

Illustration, on assumptions that are not market data (about 5 steps per margin cycle, 2.3 members on average,
activity within a 3-hour window). The daily scenario has one margin cycle per agreement per day; the intraday scenario
has four, so the same network supports about a quarter of the agreements.

| Active agreements | Transactions per day, daily | Peak per second, daily | Peak per second, intraday (4 cycles) |
|---|---|---|---|
| 20,000 | about 230,000 | about 21 | about 85 |
| 100,000 | about 1.15 million | about 107 | about 430 |
| 300,000 | about 3.5 million | about 320 | about 1,280 |

Besu's maintainers report QBFT results with four validators from about 430 to 1,200 transactions per second,
depending on the workload, and note that the rate a chain can sustain is lower than its short peak. Envelopes are
heavier than those test transactions (1 to 2 KB of ciphertext and signature checks). A sustained few hundred
transactions per second is the working assumption until phase 1 measures it. Pledge steps cost more gas for the proof
check but are a small share of steps. At 20,000 agreements the envelopes add about 25 GB a year to block history.

**If the chain becomes the limit**, in this order:

1. **Batch acknowledgements at the submission node.** A submission node, which is party to no deal, combines
   acknowledgements from unrelated members into one transaction. Acknowledgements are about half of all
   transactions. Batching by member is not used: one account acknowledging many streams would link those streams to
   the same member, which the fresh account per stream prevents (section 12.2).
2. **Network settings.** A shorter block period and a higher block gas limit, within what the validators can process.
3. **More than one network**, each with its own envelope log. Each network is a smaller crowd for a deal to hide in,
   and assets moving between networks need a bridge.

**Measurement in phase 1.**

| Measure | How |
|---|---|
| Time to Recorded | Submission to inclusion in a block, for 2- and 3-member deals |
| Time to Final | Inclusion to the last acknowledgement recorded |
| Sustained throughput | Highest rate the chain holds for 30 minutes without its transaction pool growing, under a mixed load: envelopes of 1 KB and 2 KB, acknowledgements, and 5% pledge steps carrying a proof |
| Gas per transaction | Envelope by size class, acknowledgement, pledge step |
| Member-side time per step | Decryption, private EVM execution and commitment |
| Parallel execution | Whether Besu executes envelope log transactions touching different streams in parallel |

Setup: four validators, two submission nodes, and a load generator opening synthetic streams with random encrypted
bodies at rising rates.

Targets, from the 100,000-agreement daily scenario: a sustained rate of at least 110 transactions per second, and at
that rate 99% of steps Final within 60 seconds for 3-member deals.

If a target is missed: first enable acknowledgement batching at the submission nodes and measure again; then adjust
the block period and gas limit and measure again; then record the largest number of agreements the network supports,
which replaces the illustration above as the stated capacity.

### 8.6 Instances

There is one envelope log contract per network. The chain does not enforce this: anyone can deploy a copy of the
code. The network configuration and the rulebook name the address that counts, and members, the gateway, the
regulator and the arbitrator use only that address. An envelope sent to any other address belongs to no deal.

| Alternative | Why it is not used |
|---|---|
| One contract per deal | Each deployment is a visible event from a deploying account, marking every new deal and its timing, and each address becomes another public identifier |
| One contract per flow or product | The address would show the kind of deal, the leak that uniform parameters close (section 12.1) |
| Several identical contracts for throughput | Besu's limit is per chain (block gas and block time), not per contract, and each stream's storage is already separate |

The nullifier set is also one per network. With two, the same lot could be pledged once in each. The logic registry
and the reference data registry likewise have one authoritative instance each.

### 8.7 Changing the contract

A change to the envelope log contract is made by deploying a new contract, never by changing the code at the existing
address. The contract has no upgrade mechanism and no administrator functions.

- **New streams** open on the new contract once the network configuration names it.
- **Existing streams** continue on the contract they opened on until they close. A stream that must move sooner,
  for example after a security fault, is closed and reopened on the new contract by the member-change procedure
  (section 6). The new stream's opening header names the previous stream, so the deal's history can be followed back
  across contracts (section 13).
- **Each step is judged by the code it was recorded under.** An envelope's meaning never changes after it is on the
  chain, which an upgrade in place could not guarantee.
- **The nullifier set stays one instance across versions.** Each new envelope log contract is added to the nullifier
  set's list of contracts allowed to insert, so a lot pledged through the old contract cannot be pledged again
  through the new one. Adding a contract to that list is a rulebook decision.

The cost is that two versions may run side by side for as long as old streams stay open, and member services must
support every version still in use.

## 9. Member gateway

Each member's gateway is its only connection to the shared chain. It moves envelopes and acknowledgements between the
member's service and the envelope log as opaque bytes, and knows nothing about collateral. It is written in Java and
runs as its own process beside the member's collateral service.

### 9.1 What it holds

| Holds | Does not hold |
|---|---|
| One submission account per stream: a fresh key pair that identifies nobody and needs no funds on a zero-gas network | Deal root, header, body or epoch keys |
| The stream identifiers of the member's deals, agreed offline at opening | Per-deal signing keys |
| A connection to the member's own Besu node, and the list of submission nodes | Deal state, CDM documents or plaintext of any kind |

The collateral service builds each step: it executes the transaction in the deal's private EVM (section 10.3),
encrypts the header and body, and signs the envelope through the HSM. The gateway receives the finished bytes.

### 9.2 Operations

| Operation | What the gateway does |
|---|---|
| `open`, `submit`, `acknowledge`, `reject`, `close` | Wraps the bytes in a call to the envelope log (section 8.2), signs the transaction with the stream's submission account, and sends it to a submission node |
| `submitRuling` | Used by the arbitrator's gateway only; same path |
| `markTimedOut` | Called by the gateway itself when a deadline on one of its member's streams has passed |
| `read(stream)` | Returns the stream's envelopes and acknowledgements in chain order, from the transaction data of the recorded blocks |
| `events` | Delivers new envelopes, acknowledgements and step-state changes on the member's streams to the service as they are recorded |

### 9.3 Submission

- **Through submission nodes, never the member's own node** (section 12.2). A transaction first seen from a member's
  node would identify the member.
- **Re-sending.** If a transaction is not in a block within a set number of blocks, the gateway sends the same signed
  transaction to another submission node. It can be included only once, so re-sending is safe.
- **Rotation.** The gateway spreads its streams across submission nodes, so no single operator sees all of a member's
  activity.
- **Acknowledgements** are marked as eligible for batching, so the submission node can combine them with other members'
  acknowledgements (section 8.5).

### 9.4 Following streams

The gateway reads from the member's own Besu node, so following a stream reveals nothing to anyone else. It filters
envelope log events by the member's stream identifiers, fetches each envelope from its transaction data, and passes the
bytes to the service, which decrypts and executes them. After an outage it reads every stream from the last envelope
it delivered; the chain holds every envelope, so nothing is lost.

### 9.5 Failure and compromise

| Event | Effect |
|---|---|
| Gateway down | The member's acknowledgements are late; its steps time out and go to a ruling (section 7). Other members' deals are unaffected (R15). The rulebook sets the redundancy expected (section 16.2). |
| Gateway compromised | An attacker can delay or drop the member's transactions and learn which streams belong to the member. It cannot read a deal or forge a step: it holds no deal keys and no signing keys. |

### 9.6 The current gateway

The prototype's gateway is TypeScript: about 3,500 lines and 162 HTTP routes, one per collateral operation. Each
instance signs every transaction with its participant's Besu node key, which names the participant on every
transaction (`gateway/README.md`, `gateway/src`). It keeps serving each flow until that flow moves to a private EVM
(section 15). The member gateway replaces it, and its ledger-adapter interface is not carried over.

## 10. Deal logic

The deal's business rules run in a private EVM that each member runs for each of its deals. The shared chain carries
each step as an encrypted EVM transaction inside an envelope, together with the state commitment it produces and every
member's acknowledgement. The shared chain never executes the deal logic. The design meets three aims for the logic:
it is agreed by every member and visible to authorised observers, it cannot change without every member's agreement,
and every step carries evidence that exactly that logic was executed.

### 10.1 Logic agreed at opening

- **Logic release.** The deal logic is the set of Solidity contracts for all flows, compiled with a fixed compiler
  version and settings. One hash, the logic release hash, covers the bytecode of every contract in the release. It is
  the same for every flow, so it does not reveal which kind of deal a stream runs.
- **Logic registry.** Each release is published network-wide with its release tag and commit hash in
  `finos-hack/cdm-collateral`, the compiler version and settings, the hash of each contract's bytecode, the release
  hash, the CDM version its documents follow, and the signed SLSA provenance of the published artifacts. Anyone
  holding a release hash can fetch the source, rebuild the bytecode and compare (R5).
- **Agreement.** The opening envelope names the logic release hash and the EVM rule set (the Ethereum fork rules the
  private EVM applies) in its public fields. Every member signs the opening envelope, which is each member's agreement
  to that logic for this deal. Its body carries the deployment transactions of the deal's contracts, and each member
  checks that the deployed bytecode matches the release before it acknowledges.
- **Observers.** The regulator and the arbitrator see the release hash and can check it against the registry. They
  do not sign it.

### 10.2 Logic fixed for the life of the deal

- The envelope log contract stores each stream's release hash and EVM rule set at opening. Later envelopes do not
  name the logic.
- The logic changes only through an amendment step that every member signs (section 10.9). It names the new release hash and
  carries the migration transactions. The contract accepts it only if the new release is in the registry. The change
  of release hash is visible on the chain; the reason is not.
- Each step is executed under the release in force when it was recorded, so its meaning never changes afterwards.

### 10.3 Execution and evidence

- **A step is an EVM transaction.** The encrypted body carries the call to the deal's contracts and the CDM
  documents the call refers to. The contracts hold the documents' hashes, as they do today.
- **The submitter** executes the transaction against its copy of the deal's private state and computes the new
  private state root. The state commitment is a salted hash of that root, with the salt derived from the epoch key and
  the sequence number, so that an outsider cannot test guesses of a small state against it.
- **Every other member** executes the same transaction against its own copy of the state, under the same release and
  EVM rule set, and acknowledges only if it reaches the same commitment. The EVM is deterministic, so honest members
  always agree. A difference means a fault in one member's software or state, and the step goes to Contested.
- **Block context.** Inside the private EVM, the block number and timestamp are those of the shared-chain block that
  recorded the envelope. No other outside value is visible to the contracts.
- **Evidence of execution.** The acknowledgements on the chain are each member's signed statement that executing
  that transaction under that release produced that commitment. Anyone given the keys (an arbitrator, a court, an
  observer given the body key) can execute the stream from its opening and check every commitment (R14).
- **Evidence for outsiders without keys** would need a zero-knowledge proof of each step's execution. The design does
  not use one: a general proof of the deal logic is costly to produce within intraday deadlines. Only single
  encumbrance carries a proof (section 11).
- **Implementation.** Each member's service runs the Besu EVM as a library, holding one private world state per
  deal. Paladin's Pente uses the Besu EVM the same way. This design differs from Pente in carrying every transaction,
  encrypted, on the shared chain (section 3.4).

### 10.4 The existing contracts in the private EVM

The seven flow contracts and `CollateralTypes.sol` (about 3,800 lines) carry over with three kinds of change:

| Today | In the private EVM |
|---|---|
| Calls to contracts on the shared chain (`OracleFeed` prices, default flag) | Prices and haircuts arrive as transaction inputs from signed reference data (section 10.5); default notices arrive as transactions from the oracle, a member of the deal |
| Token transfers through `TokenizedCollateral` | Instructions to the holder of record, carried out in its books when the step is Final (section 11.6) |
| Roles from public account addresses | Roles from the members' per-deal signing keys, which are the senders inside the private EVM |

The CDM Java service keeps its present role: it builds and validates the CDM documents, and the transactions carry
their hashes. A member that finds a document invalid under the CDM version of the release rejects the step.

### 10.5 Signed reference data

Eligibility schedules, haircut tables and prices change independently of the code, so they are versioned separately.

| Dataset | Publisher and signer | Where the dataset is kept |
|---|---|---|
| Market prices | The oracle | Published to all participants; hash committed in the reference data registry |
| Market-wide eligibility and haircut tables (for example a CCP's or triparty agent's schedule) | The publishing institution | Published to its members; hash committed in the registry |
| Deal-specific eligibility and haircut schedules (agreed in the CSA) | Both counterparties, jointly | Inside the deal's encrypted state, never in a public registry |

- Each dataset version is signed by its publisher. A transaction may use only dataset versions whose signature
  verifies and whose hash is committed.
- Each envelope names the dataset versions it used, and the transaction carries the values it needs from them. A
  price update between submission and execution by the other members does not change the result.
- A deal-specific schedule is part of the deal's terms. Putting even its hash in a public registry would let an
  outsider match two deals that use the same schedule, so it stays inside the deal's state.

### 10.6 Scope of a deal's logic

A deal's private EVM holds **one deal**: one stream, one step at a time.

- **Inputs, and only these:** the deal's private state, the new transaction, and the dataset values it carries.
- **Excluded:** other deals' state, the member's own books, network calls, local configuration, random values.
- **What a deal is:** one stream per agreement. For a CSA, the deal is the agreement with all trades and margin under
  it, so portfolio-level margin under one CSA is in scope.
- **Consequence:** rules that span several agreements, such as concentration limits across a member's whole
  collateral book, or cross-agreement netting, cannot be part of a deal's logic. They remain checks each member runs
  on its own data before it submits or acknowledges. A rule that must be shared across agreements needs a stream whose
  members cover all of those agreements, as with the CCP rulebook stream (section 12).

### 10.7 Determinism

The EVM is deterministic by construction, so agreement between members does not depend on coding rules in the
service. What remains to fix:

- the EVM rule set, named at opening;
- a reproducible build of the bytecode: fixed compiler version and settings, so anyone can rebuild the release and
  compare hashes;
- complete transaction inputs: values the current service reads live (prices, haircuts, the business date) are
  carried in the transaction instead. This resolves findings 1 to 4 of `docs/analysis/replay-determinism-review.md`
  for agreement between members; phase 1 fixes the findings that remain for the CDM documents the service builds,
  including the reproducible service build (finding 8).

### 10.8 Conformance

Every member must reach the same state commitment for every step. The sources of difference, and how each is fixed:

| Source | Fix |
|---|---|
| EVM library version | The logic release entry names the Besu EVM library version. A member may run another version only if it passes the conformance suite. |
| Compiler output | The release fixes the compiler version, optimizer settings and metadata settings. CI rebuilds the bytecode and checks the release hash. |
| Contract code reading values that differ between nodes | A CI check fails the release if the deal contracts read anything other than the defined block context: no `blockhash`, `prevrandao`, `gasleft`, balance-dependent logic, or calls to unknown addresses. |
| Execution parameters | Fixed for every transaction: gas limit, zero gas price, a sender address derived from the member's per-deal key, and a private chain identifier derived from the stream identifier. The block context is that of the shared-chain block recording the envelope (section 10.3). |
| State commitment | The private world-state root as the Besu EVM computes it, salted with a value derived from the epoch key and the sequence number. |
| Reference data | The transaction carries the values it uses, and the dataset hash is checked on the chain. A member holding a different dataset version rejects the step; it does not reach a different result. |

**Conformance suite.**

- A stored set of recorded streams covering every flow's normal path, disputes, substitutions and enforcement, with
  the expected commitment after every step.
- Every release, and every change of a member's EVM library, must reproduce all of it. It runs in CI, and each member
  runs it before changing its EVM library.
- Differential testing against a second EVM implementation, for example revm, to catch faults in the Besu library.
  Optional in phase 1.

**Phase 1 acceptance criteria.**

1. The corpus for `MarginCall` and `CollateralControl` matches on three member nodes, across at least two operating
   system and JVM combinations.
2. The rebuilt bytecode matches the release hash.
3. The determinism check passes on both contracts.
4. A soak run of 10,000 steps ends with no step contested because of divergence.

### 10.9 Moving open deals to a new release

- **Release kinds.** The logic registry marks each release as *optional* (new features; open deals may stay on their
  release until they close) or *required by date D* (a fault fix or regulatory change that every open deal must
  adopt by D). Each release also has an end-of-support date, until which members keep its runtime.
- **Migration.** Each release ships, for each contract, a migration from the previous release that turns the old
  state into the new one, executed in the private EVM. The conformance suite (section 10.8) includes migrated
  streams.
- **The amendment is a step.** Any member submits it, naming the new release hash and carrying the migration. Each
  other member acknowledges the execution as usual and also signs its consent. The contract applies the new release
  only when every member has signed, and it takes effect from the next step. One step at a time per stream still
  applies.
- **Bulk handling.** Each member's service keeps the list of its streams on an old release. Once the member has
  approved a release internally, the service proposes or signs the amendment on each of them, spread over quiet
  hours. At 100,000 streams and about three transactions each, a full cut-over is about 300,000 transactions, about a
  quarter of one day's load in the daily scenario of section 8.5.
- **CCP and triparty deals.** The contract applies one rule to every stream: every member signs. A CCP's or triparty
  agent's right to change its rules is enforced through the rulebook or the triparty agreement: a member that has not
  signed by date D is in breach, and the operator acts off-chain by closing out, porting or ending the arrangement. A
  different signing rule per kind of stream would be visible and would identify CCP and triparty streams.
- **A member that does not sign.** Before date D the stream stays on its release. After D the consequence follows
  from the agreement and the rulebook (R15). The chain keeps accepting steps under the old release; end of support is
  a rule for members' software, not something the chain enforces.
- **Visibility.** Each stream's change of release hash is visible, so anyone can count how many streams have moved,
  but not which deals they are.

## 11. Collateral assets

Option A1 is the design: the asset stays on its home ledger or with its holder of record, and the deal records an
encumbrance. Confidential tokens (A2, for example Zeto) are deferred.

**Holder of record.** The party that holds a lot while it is encumbered: the custodian under a control agreement, the
triparty agent, or the CCP. In the prototype, initial margin sits in the collateral control contract, which has no
operator. A designated holder node plays the custodian's part for it (section 11.4).

- The holder of record is a member of every deal that encumbers its lots (R1). Once each business day it publishes a
  commitment to its inventory of lots.
- **The proof shows one thing:** the nullifier is correctly derived from a lot that is in the holder's committed
  inventory. The circuit is fixed and independent of the CDM flow.
- **The contract, not the circuit, checks that the nullifier is unused.** A second encumbrance of the same lot
  repeats the nullifier and is rejected.
- The link between a lot and the real asset rests on the holder of record (R19).

```mermaid
sequenceDiagram
  autonumber
  participant U as Holder of record
  participant A as Pledgor
  participant C as Shared chain
  U->>C: Publish inventory commitment (each business day)
  A->>U: Request the lot's inventory path
  U-->>A: Path and nullifier for the lot
  A->>A: Produce proof of derivation and inventory membership
  A->>C: Envelope with nullifier and proof
  C->>C: Verify proof against the current or previous inventory commitment
  C->>C: Check nullifier not in the set, then insert it
```

### 11.1 Which flows carry an encumbrance proof

Only flows where the asset stays in the giver's name while it secures the deal: initial margin pledged under a
control agreement or into the control contract, triparty allocations, and pledge-style CSAs. These are the flows in
which one asset could be pledged to two deals.

Title-transfer flows (variation margin under a title-transfer CSA, bilateral repo) carry no nullifier and no proof.
Ownership passes to the receiver, and the token ledger or CSD prevents a second transfer of the same asset as it
prevents any double spend. Rehypothecation by the receiver is its right under title transfer.

### 11.2 Lot lifecycle

| Event | Rule |
|---|---|
| Nullifier derivation | The holder of record derives the nullifier as a keyed hash of the lot identifier, with its key in an HSM. The inventory commitment binds each lot to its nullifier, so the pledgor cannot produce a second value for the same lot. |
| Partial pledge | The holder splits the lot into two lots before the pledge. Only the pledged lot's nullifier is used. |
| Return | The holder retires the lot and issues a new lot identifier for the same asset, which yields a new nullifier. The old nullifier stays in the set. |
| Substitution | Retirement of the returned lot and pledge of the new lot in one step. |
| Enforcement | The holder retires the lot and issues a new lot to the secured party. |
| Changing inventory | The contract accepts proofs against the current or the previous inventory commitment. A lot retired before the previous commitment has no valid proof. |

The example below follows one lot of five apples held by a custodian.

| Step | What happens | Nullifier set |
|---|---|---|
| 1 | The custodian holds lot L1: 5 apples | empty |
| 2 | L1 is split into L2 (3 apples) and L3 (2 apples) | empty |
| 3 | L2 is pledged to deal X | tag-7f3a |
| 4 | A second pledge of L2, to deal Y, repeats tag-7f3a and is rejected | tag-7f3a |
| 5 | Deal X ends; L2 is retired and reissued as L4 | tag-7f3a |
| 6 | L4 is pledged to deal Y with its own nullifier | tag-7f3a, tag-c91e |

### 11.3 Decommission records

Every step that releases a lot (return, substitution, enforcement) carries, inside its encrypted body, the nullifier
it releases and the retired and new lot identifiers. Deal participants and the regulator can therefore account for
every nullifier from pledge to release. The release is not recorded in clear: a public link between a release and
its pledge would show each pledge's duration and the timing of returns (section 12.1).

### 11.4 Holder of record for contract-held initial margin

A designated holder node, one per asset ledger,
publishes the daily inventory commitment for the lots the control contract holds and derives their nullifiers with
a key in its HSM. It learns which lots are pledged and when, which is what a custodian under a control agreement
knows today. It is a member of the deals whose lots it holds, and it can be run by the asset ledger's operator. In
production the role falls to the real custodian, tokenization platform or triparty agent.

The two alternatives are weaker. The submission nodes (section 12.2) are designed to learn nothing about any deal,
and computing nullifiers would give them lot identifiers. A key held by the pledgor would let it derive two
nullifiers for one lot unless another party commits the lot to its nullifier, and that party is the holder node.

### 11.5 Nullifier set growth

The nullifier set is append-only and unpruned in the prototype (phases 1 to 4). Each entry is 32 bytes plus the
overhead of a Besu storage slot. At 100,000 pledges a day across the network (an assumption, not a measured figure)
the set grows by a few GB a year.

#### Production: nullifier set as an on-chain Merkle root

For production, the contract stores only the root of an indexed Merkle tree of nullifiers, the construction used by
Aztec, in place of one storage slot per nullifier.

| Aspect | Prototype: stored set | Production: indexed Merkle root |
|---|---|---|
| On-chain storage | One slot per nullifier, growing without bound | One 32-byte root |
| Check that a nullifier is unused | Contract looks up the value | The pledge proof includes a non-membership proof against the current root |
| Insertion | Contract writes the slot | The pledge proof includes the new root after insertion; the contract checks and stores it |
| Who keeps the full tree | The chain | Every member node, rebuilt from the `NullifierInserted` events on the chain |
| Concurrent pledges | Independent | Two pledges built against the same root conflict; the second is rebuilt against the new root and resubmitted |
| Circuit | Derivation and inventory membership | Adds non-membership and insertion; larger proof time |

Open for production: batching insertions per block to remove the conflict between concurrent pledges, and
whether daily batched pruning of retired nullifiers (with a proof that their lots are absent from the new inventory
commitment) is still worth having once the set is a single root.

### 11.6 Asset-level contracts

What each contract exposes today (`contracts/contracts/*.sol`, `contracts/scripts/deploy.ts`):

| Contract | What it does | What a non-party reads |
|---|---|---|
| `TokenizedCollateral` | One public ERC-20 per test asset (tUST, tMMF, tUSD, tAGY) carrying the ISIN, CUSIP and DTI; unrestricted `mint` for setup | Every member's balance of every asset at any block, and every transfer with sender, receiver and quantity: VM title transfers, pledges into `CollateralControl`, returns and enforcement |
| `ProvenanceAnchors` | One revision chain per token document (issuance record, terms, custody record, constitution, valuation), as hashes of off-chain PROV-O records | Which token a document belongs to, when it was revised, and the anchoring account. The documents belong to the asset, not to a deal |
| `RecordKeeperRegister` | The record keeper of a Registered or Claim asset (tMMF's transfer agent) confirms that its register shows the movements of a given ledger transaction; interim rules REG-1, REG-2 and REG-4 make a transfer or enforcement complete only after it | Which transaction moved a Registered asset, which asset it was, and when the transfer completed |

`TokenizedCollateral` exposes the most. Encrypting the deal streams does not help while the tokens move in clear:
each pledge, transfer and enforcement shows up as a public ERC-20 transfer.

Design:

| Contract | Proposal |
|---|---|
| `TokenizedCollateral` | **Omnibus accounts at the holder of record.** Members' tokens sit in one account per holder of record. Who owns which lot, and what is encumbered, is kept in the holder's books. The holder commits to those books once each business day through the inventory commitment (section 11). Pledge, title transfer, return, substitution and enforcement between two clients of the same holder are book entries made by the holder when the deal step is Final, and no token moves on-chain. The holder is a member of the deal, replays the step and acknowledges it, so it acts only on steps it has checked. A token moves on-chain only between two holders' omnibus accounts. That shows the asset, the quantity and the two holders, but not the clients. Tokens are minted straight into an omnibus account, so a member's holdings never sit in a public account of its own. `mint` is restricted to the issuer. |
| `ProvenanceAnchors` | **Unchanged.** Issuance, terms, custody arrangements, constitution and valuation describe the asset and are public in the real market too. The anchoring account is the issuer or record keeper, whose identity is public. Rule: a document about one holder's position, or one deal, goes in that deal's stream, never in this contract. |
| `RecordKeeperRegister` | **Retired.** The record keeper of a Registered or Claim asset is the holder of record for that asset. It keeps the register (its books), publishes the inventory commitment and derives the nullifiers. It is a member of every deal that moves its asset. Its confirmation is an envelope it submits into the deal stream, carrying its own register reference in the encrypted body. Rules REG-1, REG-2 and REG-4 become deal logic: the transfer or enforcement step completes only on a Final confirmation envelope. The record keeper's acknowledgement does not do this job: an acknowledgement says that its replay matched, while the confirmation says that its register has been updated (section 7). |

How the omnibus model works, with holder node H and its clients Bank A and Bank B:

| Event | On-chain | H's books |
|---|---|---|
| tUST minted into custody | H's account +100 | A: lot L1, 100 tUST |
| A pledges 60 to deal X with B (initial margin) | Nothing | L1 split into L2 (60, pledged to X) and L3 (40, free) |
| A pays variation margin of 40 to B by title transfer | Nothing | L3 retired; L4 (40) issued to B |
| Default; B enforces on L2 | Nothing | L2 retired; L5 (60) issued to B |
| B moves 50 to its account at another holder G | H's account −50, G's account +50 | B's lots reduced by 50 |

The holder's books are off-chain, and two things fix them on-chain: the daily inventory commitment, which stops the
holder presenting different books for a past day, and the deal streams, where every book entry from a deal step
matches a Final envelope that the deal's members replayed.

`CollateralControl` stops holding tokens. Its rules (pledge only accepted assets, release against an agreed return,
enforce after default) run in the deal's private EVM, which every member, including the holder, executes.

Holder of record by asset type, which follows from this:

| Asset type | Holder of record | Books kept by |
|---|---|---|
| Bearer token on the shared chain (tUST, tUSD, tAGY in the prototype) | Designated holder node (section 11.4); in production the custodian or tokenization platform | Holder node |
| Registered or Claim asset (tMMF) | The record keeper (the fund's transfer agent) | Record keeper's register |
| Asset held by a triparty agent | The triparty agent | Triparty agent |

What this costs:

- **Ownership rests on the holder's books (R19).** A client's evidence of its holding is the deal streams it is
  a member of, plus the holder's daily inventory commitment. This matches holding through a custodian omnibus account
  at a CSD today. A holder that misstates its books is the risk already listed in section 14.
- **Inter-holder movements stay visible.** With one holder node in the prototype there are none. Production with
  several custodians shows the holder-to-holder flows.
- **The holder learns every movement of its clients' assets.** That is what a custodian knows today, and it is a
  member of those deals under R1.
- **Initial margin segregation is a production gate.** The uncleared margin rules require initial margin to be
  segregated and protected if the custodian becomes insolvent, usually through an account per pledgor and secured
  party at the custodian. In this model that segregation is in the holder's books, inside one on-chain account. The
  token ledger stands where a central securities depository stands in conventional custody, and the holder of record
  where the custodian stands; the question for counsel is whether holder-book segregation over an on-chain omnibus
  account is treated like custodian-book segregation over a depository omnibus account. Initial margin goes into
  production under this model only with the legal opinion in section 16.3. The prototype segregates in the holder's
  books.

**If book segregation is not accepted for initial margin** in a jurisdiction, initial margin there uses segregated
on-chain accounts:

- One account per pledgor and secured party pair, under the holder's control through the control agreement, at a
  fresh address that identifies nobody.
- Pledge, release and enforcement still run in the deal's private EVM with the same encumbrance proof; only where the
  tokens sit changes.
- The account's balance, and movements between the holder's omnibus account and the segregated account (amount and
  timing), are visible on the chain. The parties are not.
- Variation margin and repo stay in the omnibus model.

### 11.7 Reconciling a holder's books with the chain

For bearer tokens, each daily inventory commitment carries a proof
that, for each token, the lots in the committed books add up to the holder's on-chain omnibus balance at the
commitment block. The contract verifies it when the commitment is published. This catches books that show more than
the holder holds. Registered and Claim assets have no on-chain balance; for them the link rests on the record keeper's
register alone.

## 12. Who sees what

"Participant" means a deal member under R1.

| Data | Deal members | Regulator with header key | Other network participants | Validators as such |
|---|---|---|---|---|
| Parties to the deal | Yes | Yes | No | No |
| Agreement type, event type, date | Yes | Yes | No | No |
| Amounts, assets, CDM documents | Yes | No | No | No |
| Lifecycle state | Yes | Event type only | No | No |
| That a stream exists, its step count and timing | Yes | Yes | **Yes** | **Yes** |
| Number of members, from the acknowledgement count | Yes | Yes | **Yes** | **Yes** |
| Which steps encumber an asset | Yes | Yes | **Yes** | **Yes** |
| That a step was contested, timed out or ruled on | Yes | Yes | **Yes** | **Yes** |
| Envelope size class | Yes | Yes | **Yes** | **Yes** |
| Kind of flow | Yes | Yes | No | No |
| Submitting account | Yes | Yes | See below | See below |

Residual exposure:

- **Activity pattern.** Stream count, step count and timing are visible by requirement (R9). A burst of steps on one
  stream can suggest a dispute.
- **Protocol events are distinguishable.** A nullifier and proof appear only on pledge steps, and rejections, timeouts
  and rulings are visible as such (section 12.1 lists the exact attributes). Business credit events are not. This
  exposure is accepted (section 12.1).
- **Submitter.** Envelopes reach the chain through designated submission nodes from a fresh account per stream
  (section 12.2).
- **Oracle default status.** `DefaultPublished(party, inDefault)` cannot stay a network-wide event. The oracle posts
  a default envelope into each affected deal stream, as a member of those deals.
- **CCP data.** Each member's margin statement belongs in the stream of that member's deal with the CCP. Default
  fund shares belong in a stream whose members are the rulebook's members.
- Measures available for production: batching, randomized submission delay, padding. Phase 1 measures the exposure
  before any of them is chosen.

### 12.1 Metadata that identifies a step type

Every attribute below is on every validator in clear. Each one is read by the envelope log contract or by
the Besu client itself to execute or record the transaction, so encrypting it would stop that check from running.

Attributes present on every Besu transaction, whatever the contract does:

| Attribute | Where it appears | Why it cannot be encrypted |
|---|---|---|
| Function selector (first four bytes of the call data) | Transaction input | The EVM uses it to choose which contract function runs. `submitEnvelope`, `acknowledge`, `reject` and `submitRuling` are different functions with different selectors. |
| Gas used | Transaction receipt | Computed by every validator while executing the call. A proof verification uses elliptic-curve pairing operations and costs far more gas than a plain envelope, so a pledge step has a distinct gas profile. |
| Call data length | Transaction input | The validators need the full call data to execute it. Padding to size classes narrows this; it does not remove it. |
| Event logs (topics and data) | Transaction receipt | Emitted by the contract so that member services can follow a stream without reading contract storage. The event name is its first topic. |
| Sender account and nonce | Transaction envelope | Besu checks the signature, the nonce and, under account permissioning, the allow-list. |
| Block number and timestamp | Block header | Set by QBFT consensus. |

How each step type is identified, with the attribute that gives it away:

| Step type | Identifying attributes | Why the contract needs them readable |
|---|---|---|
| **Pledge (encumbrance)** | A non-empty `nullifier` field; a non-empty `proof` field; the `holderInventoryCommitment` the proof is checked against; the `NullifierInserted` event; higher gas used | The contract compares `nullifier` with the stored nullifier set: a lookup needs the value itself. The verifier contract computes on the proof and its public inputs (nullifier, inventory commitment, envelope hash); a pairing check cannot run on ciphertext. The nullifier reveals nothing about the lot; its presence reveals that a pledge happened. |
| **Rejection by a member** | The `reject` function selector; the `StepContested` event; the stream's stored step state changes from `Recorded` to `Contested` | The contract decides finality: it marks a step `Final` only when it holds an acknowledgement from every other member. To do that it must tell an acknowledgement from a rejection. If both were indistinguishable ciphertext, finality would have to be decided off-chain. |
| **Timeout** | The `StepTimedOut` event; stored step state `TimedOut`; the block number at which the deadline passed, compared with the network-wide `ackDeadlineBlocks` held by the contract | The deadline is enforced by comparing the current block number with the stored deadline. Both are needed in clear for the comparison, and the result changes stored state so that the stream can move to a ruling and other deals are not blocked (R15). |
| **Ruling** | The `submitRuling` function selector; a signature that verifies against `arbitratorKey`, the network's single arbitrator public key held by the contract; the `StepRuled` event; step state changes from `Contested` or `TimedOut` to `Final` or `Voided` | The contract accepts a ruling only from the arbitrator, so it must verify the signature against that public key. The key is public by nature; it is the same for every stream, so it does not tell streams apart. |
| **Member change** | A closing envelope that ends a stream (`StreamClosed` event), followed by an opening envelope of a new stream | The contract must stop accepting steps on the closed stream. The link between old and new stream is not on-chain, but the timing of a close and an open is. |

What remains hidden in every case: the parties, the amounts and assets, which lot was pledged, why a member rejected,
and what a ruling decided beyond `Final` or `Voided`.

**Accepted exposure.** An outsider can tell that some stream had a pledge, a rejection, a timeout, a ruling or a
member change, but not whose stream it is or why. Rejections, timeouts and rulings usually reflect an operational
fault (a member offline, a software fault) rather than a credit event, and tying one to a firm would need a timing
match with public information. Hiding rejections and timeouts would move finality and deadlines off the chain, which
R10 and R18 rely on. The design therefore accepts this exposure.

Measures that would reduce it. The design uses none of them; the first can be added if phase 1 shows that visible
pledge steps let outsiders link streams to firms:

| Measure | What it hides | Cost |
|---|---|---|
| A dummy nullifier and proof on every step | Which steps are pledges | A proof on every step; a nullifier set that grows with every step; higher gas on every step |
| One entry function for envelopes, acknowledgements and rejections, with the type inside the ciphertext | The selector difference | The contract can no longer decide finality or contested state; that moves to the members, and the visible record no longer shows whether a step is final |
| Uniform event names | The event difference | Same consequence as above for any event the contract must act on |
| Arbitrator submits through one-time accounts | Which account submitted the ruling | None on-chain, but the state change from `Contested` to `Final` or `Voided` still shows |

**Privacy constraints on protocol parameters.** Any parameter the contract reads in clear must be the same for every
stream, or it tells streams apart:

- **One acknowledgement deadline for the whole network.** The contract holds a single `ackDeadlineBlocks`. A value
  per flow or per step type would show what kind of deal a stream is.
- **One arbitrator key for the whole network.** A key per deal or per counterparty pair would let an observer group
  streams by key.

The values themselves are rulebook items (section 16.2).

### 12.2 Submission path

Every Besu transaction carries a
sender account, and a transaction first appears on the network from the node it was submitted to. Without measures,
both would link a stream to the member behind it. The contract does not need either: it authorizes each envelope and
acknowledgement by the member's per-deal signature (section 6).

1. **Designated submission nodes.** Validators run by institutions that are party to no deal (the market operator
   and at least one other independent operator) accept transaction submissions from members. Members do not submit
   through their own validator.
2. **A fresh account per stream.** The transaction sender is an account created for the stream. It identifies
   nobody. A fresh account per step would add nothing, because the stream identifier already links a stream's steps.
   The network runs with zero gas price, so fresh accounts need no funding, and without an account allow-list.
   Node permissioning still controls which nodes may join.
3. **Fallback against censorship.** A member submits to one submission node. If the transaction is not in a block
   within a set number of blocks, the member sends the same signed transaction to another submission node. The
   transaction can be included only once, so resubmission is safe.
4. **Rotation.** A member rotates among submission nodes, so no single operator sees the origin of all its streams.

What each party learns:

| Party | Learns |
|---|---|
| The submission node's operator | That a given member submitted a given transaction, for the transactions it forwarded |
| Other validators and participants | That a fresh account submitted an envelope; not which member |
| The permanent chain record | Fresh accounts only |

#### Compared with Canton

Canton has the same structure: each participant submits to a sequencer, and the sequencer layer orders and
distributes. This design takes that structure and adds to it.

| Aspect | Canton | This design | Difference |
|---|---|---|---|
| Who learns the submitter | Every sequencer a participant submits to. Participants are authenticated members of the synchronizer, and each submission comes from an identified participant. | Only the submission node that forwarded the transaction. | Same in kind. |
| Submitter identity in the retained record | The sequenced history records the authenticated sender of each message, for as long as the history is retained. | The chain records only fresh per-stream accounts. The link to the member is not stored anywhere on-chain. | **Enhancement:** the permanent record does not identify who submitted. |
| Spreading what operators learn | A participant can connect to several sequencers to reduce its trust in any one. | Members rotate among submission nodes, so each operator sees only part of a member's activity. | **Enhancement:** rotation is a stated rule of the design. |
| Censorship by one operator | Fewer than one third of the BFT ordering nodes may be faulty; a participant can use several sequencers. | Resubmission of the same signed transaction to another submission node; QBFT tolerates fewer than one third faulty validators. | Equivalent. |
| Separation from other trust roles | Sequencer operators also hold the retained message history (section 3.3). | Submission is separate from escrow (section 6.1); a submission node holds no keys and no deal data. | **Enhancement:** knowledge of submitters is not combined with recovery powers. |
| What other participants learn | Nothing: there is no broadcast to participants. | That some stream is active and when, by requirement R9 (section 12.1). | Canton hides more here. This design shows the flow by requirement. |

Canton sources: ordering and consensus (https://docs.canton.network/overview/reference/ordering-consensus),
decentralization of sequencers and sequencer connections (https://docs.canton.network/overview/reference/decentralization).
Read 2026-11-24; Canton was not run. The statement that Canton's retained history records the sender of each message
follows from participants being authenticated sequencer members; the storage format was not checked.

## 13. Regulator access and disputes

```mermaid
sequenceDiagram
  autonumber
  participant M as Deal members
  participant C as Shared chain
  participant R as Regulator
  participant E as Escrow holders
  participant X as Arbitrator or court

  Note over M,R: Deal setup
  M->>C: Opening envelope, with the header key encrypted to the regulator
  M->>E: Shares of the body key
  Note over M,R: Each step
  C-->>R: Envelope
  R->>R: Decrypt header

  Note over M,X: Dispute
  M->>C: Rejection or dispute envelope
  M->>X: Epoch keys for the disputed business days, regenerated in the member HSM
  X->>C: Read the stream in chain order
  X->>X: Decrypt and execute the stream in a private EVM under the deal's logic release
  X->>C: Ruling envelope, signed with the network's arbitrator key
```

- One member can prove a deal's content alone. The chain fixes order and content, so two members cannot present
  different histories (R4, R14). A member that has lost an HSM uses its duplicate (section 6.1).
- The regulator never receives body keys and cannot freeze or reverse a step.
- **The header key travels in the opening envelope.** The opening envelope carries
  the header key encrypted to the regulator's public key. Only the regulator can open it. Every opening envelope
  carries one, so its presence reveals nothing about a deal. The regulator acknowledges nothing on-chain and is never
  needed online for a deal to proceed; it may acknowledge privately through its own off-chain interface.
- **The regulator monitors completeness.** The regulator reads every opening envelope and decrypts its header key.
  An opening envelope whose encrypted header key it cannot decrypt, or whose header does not open with that key, is a
  breach it escalates outside the chain. It can identify the parties from the header of that stream's other
  envelopes, if the header key is valid, or ask the submission node operator that forwarded the opening envelope
  otherwise (section 12.2).
- **Header fields:** party identifiers, agreement type, the CDM event type and date, and, in an opening envelope that
  follows a member change, the identifier of the immediately previous stream.
- **Following a deal's history across member changes.** An opening envelope's header names only
  the immediately previous stream, never the full list. To go further back, the regulator opens that stream's
  opening envelope and reads its header, and so on until it reaches an opening envelope with no previous stream. The
  regulator holds the header key of every stream, so it can follow the whole chain; header size stays fixed however
  many times a deal changes members.

## 14. Risks

| Risk | Effect | Measure |
|---|---|---|
| No rule check outside the deal | All members of a deal together can record an invalid step | Holder of record as a member of asset steps; same property as Canton and Paladin |
| Fault in a member's private EVM or state | That member computes a different commitment; the step is contested | Conformance (section 10.8): fixed library, compiler and execution parameters; determinism check; conformance suite on recorded streams |
| Logic needs to change during a deal | The deal keeps running the agreed release until every member signs an amendment | Amendment step (section 10.2); releases published in the logic registry |
| Member offline | Its streams stall until the deadline, then go to a ruling | Deadlines; operational standards for members |
| Member loses an HSM | Cannot read its deals or derive epoch keys until restored | Duplicate HSM or HSM cluster with the same key-encryption key (section 6.1) |
| Body key leak | That deal's history is readable by whoever holds the chain data, permanently | Body key wrapped and used only inside the HSM; one-business-day epoch keys online |
| Ciphertext is permanent | Data cannot be erased, only made unreadable by destroying keys. Brazil's central bank cited a data-protection conflict when it shut Drex down (press reports) | Keep personal data out of envelopes; legal review per jurisdiction (R17) |
| Flaw in the encumbrance circuit | A lot could be encumbered twice, or a valid pledge refused | Small fixed circuit; independent review |
| Holder of record misstates its inventory | Encumbrances of assets that do not exist | Inherent to A1; holder controls and audit |
| Book segregation of initial margin not accepted in a jurisdiction | Initial margin cannot go into production there under the omnibus model | Production gate: legal opinion per jurisdiction (section 16.3); otherwise segregated on-chain accounts (section 11.6) |
| Public-key encryption broken while ciphertext is still on the chain | Escrow shares and header keys become readable, and with them deal bodies and headers | Post-quantum or hybrid algorithms for escrow shares and header-key delivery, chosen in the phase 1 specification (R17) |
| Member gateway compromised | Delay or loss of that member's transactions; its streams identified | Gateway holds no deal keys or signing keys (section 9.1); acknowledgement deadline and ruling (section 7) |
| Submission node operator logs origins | It learns which member submitted the transactions it forwarded | Operators party to no deal; rotation among submission nodes; submission kept separate from escrow (section 12.2) |
| Validator collusion | Reordering or censorship. QBFT tolerates fewer than one third faulty validators | Validator set larger than any deal, with at least one validator that is party to no deal |
| The project owns the protocol | No vendor support and no outside review by default | Standard primitives; commission a review before production use |
| Chain throughput | One transaction per envelope and per acknowledgement; at high deal volume the chain, not the contract, is the limit | Measure sustained throughput in phase 1; batch acknowledgements at the submission node; then network settings (section 8.5) |

## 15. Prototype plan

Each phase ends with something that runs on the local Besu network. No requirement is claimed as met until its phase
has run.

```mermaid
flowchart LR
  P1["Phase 1<br/>Envelope log, private EVM per deal,<br/>acknowledgements, encumbrance proof,<br/>holder of record<br/>one margin call flow"]
  P2["Phase 2<br/>Regulator header key<br/>proof by one party with epoch keys"]
  P3["Phase 3<br/>Threshold escrow, member change,<br/>key destruction, release amendment"]
  P4["Phase 4<br/>Remaining flows,<br/>retirement of the visible path"]
  P1 --> P2 --> P3 --> P4
```

| Phase | Shows | Informs |
|---|---|---|
| 1 | R1, R3, R4, R5, R6, R9, R10, R11, R15, R18, R19; the member gateway (section 9); one margin call flow running in private EVMs under an agreed release, with `MarginCall` and `CollateralControl` adapted (section 10.4), encumbrance proofs, the holder of record's books and lot lifecycle (section 11), and the remaining replay review findings fixed; conformance with the acceptance criteria of section 10.8 | What an outsider can infer; acknowledgement latency, proving time and sustained throughput against the targets of section 8.5 |
| 2 | R2, R14 | Regulator model; key derivation |
| 3 | R16; R17 by destroying every key copy of one closed test deal and showing its envelopes no longer open; threshold escrow; moving open deals to a new release (section 10.9) | Production nullifier set (section 11.5) |
| 4 | R8 across the flows; no flow left on the fully visible path | Readiness for a wider trial |

Effect on the current contracts:

| Current contract | In this design |
|---|---|
| `MarginCall`, `RepoSettlement`, `SecuritiesLoan`, `TripartySettlement`, `PortfolioReconciliation` | Run in each deal's private EVM, adapted as in section 10.4. Events become envelopes. |
| `CollateralControl` | Runs in the private EVM; it holds no tokens, and asset movements become instructions to the holder of record (section 11.6). |
| `CcpClearing` | One stream per member with the CCP, and one stream for the rulebook's members. |
| `OracleFeed` | `PricePublished` stays public as committed reference data. `DefaultPublished` becomes per-deal envelopes. |
| `TokenizedCollateral` | Balances move into holder omnibus accounts; client holdings and movements are book entries of the holder of record (section 11.6). |
| `ProvenanceAnchors` | Unchanged: token documents stay public. |
| `RecordKeeperRegister` | Retired. The record keeper confirms inside the deal stream (section 11.6). |

The prototype builds all four phases, one after another. Until a flow moves, it keeps full visibility on test data.

## 16. Open items

### 16.1 Decisions still open

None.

### 16.2 Network rulebook items

These are operating rules of the network, outside this design. The design constrains them only as stated.

1. **Acknowledgement deadline value.** One value for the network (section 12.1).
2. **TimedOut handling.** Late acceptance or voiding by ruling, as in the state diagram in section 7.
3. **Arbitrator.** Who holds the single network arbitrator key (section 12.1); the market operator in the prototype is
   a candidate.
4. **Validator set.** The number of validators and who runs them. The design needs at least one validator that is
   party to no deal (R4).
5. **Logic releases.** Registering a new release; its kind (optional, or required by a date); its end-of-support
   date; and the consequences for a member that does not sign a required amendment (sections 10.1, 10.2 and 10.9).
6. **New envelope log versions.** Naming a new contract in the network configuration, adding it to the nullifier
   set's insert list, and when old streams must move (section 8.7).
7. **Redundancy and conduct.** Redundancy required of members that belong to many deals and of network services, and
   the consequences for a member that withholds acknowledgements or acts in bad faith (R15).

### 16.3 Conditions before production

1. **Initial margin segregation.** A legal opinion for each jurisdiction where the network operates, confirming that
   initial margin segregated in the holder of record's books over an on-chain omnibus account meets the margin rules
   and survives the holder's insolvency. Without it, initial margin in that jurisdiction uses segregated on-chain
   accounts (section 11.6).

## 17. Sources

Repository: `contracts/contracts/*.sol`; `contracts/scripts/deploy.ts`; `architecture/README.md`;
`docs/analysis/bank-use-of-besu.md`; `docs/analysis/replay-determinism-review.md`.

External, read 2026-11-23 to 2026-12-05, not exercised:

- Hulek, Peresini, Homoliak, "A Unified Framework for Contract-Validated Benchmarking of Zero-Knowledge Proving
  Systems", IACR ePrint 2026/1729, https://eprint.iacr.org/2026/1729 (cost of general proofs; section 10.3)
- Besu QBFT performance test results, Hyperledger wiki, https://wiki.hyperledger.org/x/HQPBBw and
  https://wiki.hyperledger.org/x/-wGsBw (throughput figures in section 8.5)
- Avalanche Etna upgrade and L1 validator fees, https://www.avax.network/blog/etna-enhancing-the-sovereignty-of-avalanche-l1-networks;
  Citi's test on Spruce, https://avax.network/blog/citi-tests-benefits-of-private-markets-tokenization-with-avalanche-evergreen-subnet-spruce;
  Encrypted ERC, https://docs.avax.network/integrations/encrypted-erc (read 2026-12-07; section 3.8)
- Paladin documentation, https://lfdt-paladin.github.io/paladin/head/; Pente, https://lfdt-paladin.github.io/paladin/head/architecture/pente/ and
  https://lfdt-paladin.github.io/paladin/head/concepts/private_evm/; data transports,
  https://lfdt-paladin.github.io/paladin/head/architecture/data_and_registry/ (read 2026-12-05)
- Canton documentation, https://docs.canton.network/overview/learn/privacy-model
- Besu documentation, private transaction processing (deprecated),
  https://besu.hyperledger.org/private-networks/concepts/privacy/private-transactions/processing
