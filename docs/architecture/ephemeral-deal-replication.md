# Design #3: ephemeral deal replication

Status: design, version 1, 2026-12-23. Not built. konspekt entity: `investigation-ephemeral-deal-replication`.
Requirements: `claude/ephemeral-deal-requirements.md` in the claude.ai Project "CDM collateral" (R1 to R19, N2, N3).

This design is an alternative to the on-chain privacy design (design #2, Word version 1.15), which is not changed.
The original prototype (design #1) must keep working while this design is built.

## 1. Scope

The design covers the privacy and integrity of a collateral deal between financial institutions: the agreement, its
parameters, and its history of lifecycle events. It also covers how deal steps instruct the holder of the collateral,
including tokenized collateral held in omnibus accounts.

There is no blockchain for the deal and no shared online view of it. Each party keeps its own copy of the deal. Every
state change is replayed by every party that validates the deal and confirmed by enough of them.

## 2. Principles

1. **Agreement rule.** Every matter that affects a deal needs all transacting parties plus at least one extra
   validator. It applies to a step becoming final, to amendments (including changes of logic), to signed test
   results, and, as "all *other* transacting parties plus at least one extra validator", to recovery of a lost copy.
2. **Tamper-proof against the transacting parties.** The transacting parties can change a deal going forward if they
   all agree. They cannot rewrite or hide a step once validators hold it, even acting together.
3. **Bad faith is outside the design.** Any party acting in bad faith can break a deal, for example by refusing to
   sign. Legal agreements and regulators deal with that. The design leaves the parties with evidence and does not try
   to force a deal forward.
4. **Same Rosetta as the prototype.** The design only adds Rosetta; it never changes what the prototype uses.

## 3. Party types and functions

What a party is and what it does in a deal are separate.

| Function | What it means |
|---|---|
| Observe | Have access to the deal's data |
| Transact | Send data and signals into the deal, sign steps, and change the deal if all transacting parties agree |
| Validate | Receive every step, replay it, compare hashes, then acknowledge or reject it; keep a copy of the deal |
| Supply data | Provide signed inputs, for example prices |
| Carry out instructions | Move or lock collateral after a final step, and confirm it |

| Party type | Observe | Transact | Validate | Other function |
|---|---|---|---|---|
| Banks and counterparties (those lending and borrowing), including a CCP after clearing | yes | yes | must | |
| Triparty agent | yes | for the steps it calculates (allocations, revaluations, substitutions) | must | Carry out instructions |
| Regulator | yes | | yes | |
| Custodian or other holder of record | yes | | yes | Carry out instructions |
| Oracle | no | | no | Supply data |

- A party that transacts must validate. Every validator observes, and no party observes without validating.
- An **extra validator** is a validator that does not transact in the deal. Every deal needs at least one.
- At least one regulator validates every deal; a deal cannot opt out. The regulator is therefore always an extra
  validator.
- Which parties may validate a deal is settled offline, by legal agreement and an offline handshake. The protocol has
  no eligibility rule.

## 4. Deal logic and what is hashed

### 4.1 Rosetta

All deal logic is Rosetta, including who may send which step in which state (section 6.3). The original prototype's
`cdmx` extension is already written entirely in Rosetta on CDM 7.7.0.

- **Add only.** The final design never changes the behaviour of an existing `cdmx` function or type. Everything it
  adds goes into one new namespace. New attributes on existing types are optional. The prototype's `cdm-ext` tests
  run on every change.
- **Code-implemented functions.** Rosetta cannot express rounding or date arithmetic, so CDM implements such
  functions in Java and marks them `[codeImplementation]`. `cdmx` calls `RoundToNearest`, `RoundToPrecision`,
  `DateDifference`, `LeapYearDateDifference` and `CalculationPeriod` directly. The Java source of every such function
  a deal reaches must live in a FINOS repository; CDM publishes its own with each release.
- **Later contribution.** Rounding and date operations could be proposed for Rosetta to FINOS, which would remove the
  need for Java.

### 4.2 The spec hash

Each deal fixes a **spec hash** at opening. It is the SHA-256 of a manifest. The manifest lists, sorted by path, each
file's path and the SHA-256 of its raw bytes (UTF-8, LF line endings), for:

- the Rosetta sources of the CDM release and of `cdmx` (common logic, public);
- any Rosetta written for the deal (deal-specific logic);
- the Java source of every `[codeImplementation]` function the deal reaches;

and names, as text, the CDM release (7.7.0 for the prototype) and the code generator version (`rune-maven-plugin`
10.15.1). Built jars are not hashed.

- Common sources stay in public repositories. Deal-specific source is sent with its hash over the deal's secure
  connections (section 11), not kept in a repository. Each party keeps its own copy.
- The code generated from these sources is the authority in a dispute. A conformance suite may be used for testing,
  not as the authority.
- A deal moves to a new spec version only by an amendment (section 8).
- Every hash names its algorithm, so the hash algorithm can change for new deals.

### 4.3 Deal state and its hash

- Deal state and CDM events are canonicalized with RFC 8785 (JSON Canonicalization Scheme) over CDM's JSON.
- Before canonicalization: decimals are JSON strings with no exponent and no trailing zeros; null and empty values are
  dropped; CDM `meta` fields (`globalKey`, `externalKey`, `location`) are excluded.
- **List order is part of the data and is never changed.** Every list keeps the order in which its items were created
  or received. Nothing reorders a list except an explicit Rosetta operation such as `sort`. No list is sorted before
  hashing.
- The **state commitment** is the SHA-256 of the canonical state. It is not salted: hashes travel only between
  parties who see the full deal.
- **Determinism test:** each step is run in two separate JVMs and the commitments are compared. A failure in `cdmx` is
  fixed under the add-only rule; a failure in CDM's Java is reported to FINOS.

## 5. Opening a deal

1. **Offline handshake.** The parties agree the legal agreement, which parties transact and which validate, and
   exchange their public signing keys, API endpoints and TLS certificates.
2. **Opening state.** It records: the parties and their functions; every party's signing key, endpoint and TLS
   certificate; each oracle's key; the spec hash; and the deal's settings:

   | Setting | Default |
   |---|---|
   | Rejection window | 10 minutes |
   | Number of retries and wait between them | set per deal |
   | Fix period before cancellation | 24 hours |
   | Signed test results required for amendments | no |

3. **Step 0.** Every party computes the commitment of the opening state and signs it. Step 0 is final under the
   agreement rule.

## 6. Steps

### 6.1 Message format

Every message (step, acknowledgement, rejection, cancellation record, test result) is a DSSE envelope signed with the
sender's P-256 key, carrying canonical CDM JSON.

### 6.2 What a step carries

| Field | Purpose |
|---|---|
| Deal ID, sequence number n | Identify the step |
| Commitment of agreed state n−1 | Links the steps into a chain |
| Spec hash | The logic the step runs under |
| CDM event | The input to the step |
| Oracle inputs, with the oracle's signatures | Prices and other data the step uses |
| Proposed commitment of state n | What the sender computed |
| Sender's signature | Over all of the above |

### 6.3 Who may send a step

Rosetta has no built-in state machine or permission construct, so the deal logic includes a function (illustration
name `StepAllowed`) that takes the state, the step and the sender's role and says whether that sender may send that
step. It ends in `else False`, so a state it does not mention allows nobody. The sender's role comes from matching the
step's signature against the parties in the opening state.

Where two parties may act in the same state and both send step n, a Rosetta ranking function decides; the
lower-ranked step is rejected by all validators.

### 6.4 Replay and answers

Each validator checks the sender (`StepAllowed`), checks the oracle signatures, applies the event to its own copy of
state n−1 under the spec, computes the commitment and compares it with the sender's. It then sends one of three
answers to every other party:

| Answer | Meaning | What happens |
|---|---|---|
| Acknowledge | The commitments match | The step can become final |
| Reject | The commitments do not match, or the step breaks the logic | See section 7 |
| No reply | Unknown | The step is retried the set number of times, then the deal goes offline; it resumes from the latest agreed state when the reply arrives |

A rejection from any validator counts the same, whatever its party type.

### 6.5 Finality

A step is **final in the deal** when every transacting party has signed it, at least one extra validator has
acknowledged it, and no validator has rejected it within the rejection window. The window ends early once every
validator has answered.

- A rejection that arrives after the window does not undo a final step; it stops the next one.
- The time in each extra validator's signed acknowledgement is the trusted time of the step, for example against a
  margin-call deadline.
- **Legally settled** is a separate point, set by the agreement, the holder's terms or the law.

## 7. Rejection, disagreement and cancellation

- **Rejected by all validators:** only that step is discarded. The deal continues from the latest agreed state, and
  the rejected step stays in every validator's copy.
- **Validators disagree, or recovered copies do not match (section 13):** the parties have the fix period (default 24
  hours) to resolve it. If they cannot, the deal is cancelled:
  - each party adds a signed cancellation record to its own copy, naming the latest step it holds and the reason, and
    sends it to all other parties;
  - each party keeps its copy unchanged as evidence;
  - the holder of record leaves the collateral where it is until dispute resolution or a court instructs otherwise;
  - the dispute is resolved outside the protocol.

## 8. Amendments

An amendment changes the deal's terms, its logic (spec hash), a party's key, endpoint or certificate, an oracle, or
the deal's settings. It follows the agreement rule: every transacting party signs it and at least one extra validator
agrees. An extra validator may refuse an amendment; a refusal counts like any rejection.

- **Amend and resend.** A step rejected for breaking the agreed logic may be sent again after an amendment of the
  logic, as two new steps (the amendment, then the step).
- **Retesting.** Every party tests new logic in its own way before it signs.
- **Signed test results** (optional per deal for now):
  - test cases are data in CDM JSON: a starting state, an event and the expected state commitment;
  - the amendment carries the hash of the case set next to the new spec hash; the proposer supplies the cases and
    other parties may add cases before signing;
  - every transacting party and at least one extra validator run the cases and write the results as a CTRF (Common
    Test Report Format) report, wrapped in an in-toto statement whose subject is the spec hash and the case-set hash,
    and signed in a DSSE envelope with P-256;
  - the records are shared under the agreement rule and kept in every validator's copy;
  - when the deal's flag is set, an amendment needs passing records from every transacting party and at least one
    extra validator before it can become final; a party whose case fails does not sign and says why.

## 9. Change of parties

As in designs #1 and #2, any change of a deal's members closes the deal and opens a linked one. This covers novation,
porting, CCP clearing, a change of holder of record, and any other change of validator.

- The close step follows the old parties' agreement rule and carries the prototype's CDM event (`CcpNovation`,
  `CcpPorting`).
- The new deal opens under the new parties' agreement rule. Its opening state names only the previous deal.
- A joining party receives only the current state and checks it against the old deal's last commitment. It receives
  no history.
- A leaving party keeps its copy up to the close and receives nothing afterwards.
- The regulator validates both deals and can follow the chain back.

## 10. Collateral and tokens

- **Holder of record.** The custodian, record keeper or triparty agent that holds a lot validates every deal that
  encumbers it, so it checks each step before it acts. It acts only on final steps. Its confirmation that a movement
  settled is a signed input recorded in the next step.
- **Single encumbrance.** The holder of record prevents the same lot from securing two deals at once, because a deal's
  own parties cannot see other deals.
- **Omnibus accounts,** as in design #2. Tokenized collateral sits in one account per holder. Pledges, returns,
  substitutions and enforcement between clients of the same holder are book entries in its books. A token moves on its
  ledger only between two holders' omnibus accounts.
- **Substitution** is one step carrying both legs, as in design #2. The holder books both legs together once the step
  is final. A failed settlement is an ordinary step the logic handles.
- **Regulator's view of the token ledgers.** Each holder sends the regulator a signed statement, per token, of the
  total of its books and its omnibus balance, whenever its books for that token change; the regulator can also ask
  for one at any time. The regulator checks the balances itself through its own read-only node on each token ledger.
  The statement is a report outside any deal.
- **Shared with design #2:** Rosetta and tokenization are what link the two designs.

## 11. Transport

- For now, messages travel over direct APIs between each pair of parties, using TLS 1.3 with both sides authenticated
  by certificate. TLS 1.3 creates a fresh key for every connection and discards it afterwards.
- Endpoints and certificates come from the opening state. A party that is briefly unreachable is covered by the
  retries.
- A relay or an existing financial network can be added later as another route without changing the messages.

## 12. Keys and cryptography

- Signatures: ECDSA on curve P-256 with deterministic signatures (RFC 6979). Key exchange: ECDH on P-256 (within TLS
  1.3). Subject to change if and when required.
- Every signature, key and connection names its algorithm, so a deal can move to post-quantum algorithms (ML-DSA,
  ML-KEM, or hybrids) by amendment.
- Each bank's signing keys are held in its hardware security module.
- **Lost or compromised key.** The owner repeats the offline handshake to prove its identity and give its new key. The
  other transacting parties and at least one extra validator record the new key in an amendment. Any step signed with
  the old key after the reported time of compromise is rejected.

## 13. Storage and recovery

- **What each party keeps, per deal:** the current state; every signed message in order; test results; and the Rosetta
  and Java source the deal's hashes refer to.
- The store is append-only until the retention period ends, encrypted at rest with the key in the party's HSM, and
  re-verified (hash chain and signatures) on start-up.
- **Export format,** for recovery and dispute resolution: the signed DSSE envelopes in order.
- The storage technology and backups are each party's choice.
- **Recovery of a lost copy.** The party rebuilds its copy from all N−1 other transacting parties, where N is the
  number of transacting parties; when N = 2, from the other party and at least one extra validator. The copies must be
  identical up to the latest final step. If they differ and the parties cannot fix it within the fix period, the deal
  is cancelled (section 7).
- **Retention** periods follow regulatory record-keeping policies and are outside this design.

## 14. Relation to designs #1 and #2

| | Design #2 (on-chain, Word version 1.15) | Design #3 |
|---|---|---|
| Deal record | Encrypted envelopes on a shared Besu chain | Each party's own copy; no shared view |
| Deal logic | Solidity in a private EVM per deal | Rosetta, replayed by every validator |
| Logic hash | Bytecode release hash | Hash of Rosetta and code-implemented Java sources |
| Ordering and time | QBFT chain order | Allowed-sender rule and ranking; extra validators' signed times |
| Regulator | Header key only | Validates and sees every deal |
| Visible flow (R9) | Stream activity visible | None; R9 dropped |
| Single encumbrance | Nullifiers and proofs | Holder of record |
| Holder books against ledger | Daily books-to-balance proof | Holder statements checked through the regulator's ledger node |
| Change of parties | Close and reopen | Close and reopen |
| Permanence | Ciphertext on the chain permanently | Copies deleted at the end of retention |

Design #2 stays as it is. Design #1 is protected by the add-only rule for Rosetta and by running its tests on every
change; before any build, its current state is frozen with a tag.

## 15. Open items

1. **Timing figures.** Measured replay and signing times, to check the 10-minute default window and the retries
   against same-day and intraday deadlines (R8, R12).
2. **Substitution across two holders.** Tying the two legs together is open in both designs.
3. **Review of the requirements** by the project owner, end to end.
