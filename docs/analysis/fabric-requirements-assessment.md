# Hyperledger Fabric against the deal-privacy requirements

Assessment for the investigation into a simpler mechanism for private, tamper-proof, automatically executed deals
(2026-12-07). It tests Hyperledger Fabric with Go chaincode against the three requirements the owner stated for that
investigation, and against R1 to R19 of `docs/architecture/onchain-privacy.md`. Fabric was not run for this
assessment; statements about it come from its documentation and the sources at the end.

## The Fabric arrangement assessed

- **One channel** for the collateral network, with every institution's peers and an ordering service run by
  institutions that are party to no deal (Raft, or SmartBFT from Fabric 3.0).
- **Deal data in implicit private data collections.** Every chaincode has an implicit collection per organization.
  The deal chaincode writes each deal's data into the implicit collection of each deal member, and a header subset
  into the regulator's. Only hashes go into blocks and onto every peer.
- **Endorsement:** a key-level (state-based) endorsement policy on each deal's keys names every deal member, so every
  member executes and signs every step. Fabric allows endorsement policies at chaincode, key and collection level.
- **Single encumbrance:** each pledge writes a salted key for the lot to the channel's public state, endorsed by the
  holder of record; Fabric's version check rejects a second write to the same key.
- **Logic:** the deal contracts rewritten as Go chaincode, one chaincode definition approved by the channel's
  organizations.

Explicit collections defined per deal are not used: collection definitions are part of the chaincode definition, which
every channel organization approves, so a collection per deal would need a chaincode definition update per deal.

## The owner's three requirements

| Requirement | Result | Reason |
|---|---|---|
| a) Data and logic immutable and tamper-proof | **Part** | Every peer and orderer holds the ordered hashes and endorsements, so tampering is evident to all. The data itself is held only by the deal's members; if all of them lose or alter it, the hash shows the mismatch but cannot restore it. Logic: the chaincode definition (name, version, sequence, endorsement policy, collections) is agreed by the channel's organizations, but it does not fix the code itself; that members run the same code is shown by their endorsement results matching. |
| b) Transparency limited to a pre-defined set of participants | **Part** | Deal data reaches only the members' (and regulator's) peers. But each transaction carries its endorsers' signatures, so every channel member can see which organizations endorsed, and therefore who deals with whom and how often. |
| c) Guaranteed automated execution of logic | **Yes** | Chaincode runs on the endorsing peers of every deal member; all peers check the endorsement policy and version conflicts before committing. Guaranteed by the members, as in the current design. |

## R1 to R19

| Req. | Requirement | Result | Note |
|---|---|---|---|
| R1 | Members see all | Yes | Members hold the deal data in their implicit collections |
| R2 | Regulator sees part | Yes | Header subset written to the regulator's implicit collection |
| R3 | Others see no data | **Part** | No deal data, but endorser identities show the parties to every transaction |
| R9 | Flow visible to all | Yes | Transactions and hashes are on every peer |
| R4 | Record beyond the deal's parties | **Part** | Hashes and endorsements only; the data stays with the members |
| R10 | Evidence beyond the deal's parties | Yes | Ordered hashes and endorsement signatures on every peer and orderer |
| R5 | Public logic | Part | The chaincode definition is agreed and visible on the channel; the code is installed only where it runs, and its identity is not part of the definition |
| R6 | Keys distributed offline | n/a | Protection is by distribution of data, not encryption; identities come from each organization's certificate authority |
| R7 | Rules enforced (as relaxed) | Yes | Every member endorses; no zero-knowledge proof needed |
| R8 | Scale of flows, rules, asset types | Part | Rules rewritten as Go chaincode; throughput not assessed here |
| R11 | Single encumbrance, hidden | Yes | Salted public key per lot with version check and holder endorsement; the lot is not revealed |
| R12 | Timeliness | Not assessed | Execute-order-validate adds no acknowledgement round; to be measured |
| R13 | Credit events stay inside the deal | Part | Event content is private; the parties to each transaction are visible |
| R14 | Proof by one party | Yes | A member shows the private data; anyone can hash it and compare with the ledger |
| R15 | Independence between deals | Yes | A missing member blocks only transactions that need its endorsement |
| R16 | Change of parties | Yes | Continuing members write current state into the new member's implicit collection; earlier data is not shared |
| R17 | Retention and erasure | Yes | Private data can be purged (automatically after a set number of blocks, or by the chaincode since Fabric 2.5); the hash remains as evidence |
| R18 | Finality stated precisely | Yes | Ordered and validated transactions are final; no forks |
| R19 | Link to the real asset | Yes | Holder of record endorses pledges and keeps its books in its implicit collection |

## What Fabric removes from the current design

The envelope log contract, envelope encryption, epoch keys and the HSM key hierarchy, threshold escrow, the private
EVM per deal, the encumbrance circuit, the nullifier set and the submission nodes. Fabric's collections, endorsement
policies, ordering service and purge cover their functions.

## What it costs or leaves open

1. **Parties are visible to every channel member** (R3, R13, requirement b). Hiding endorser identities needs
   cryptography Fabric does not provide (research on ring signatures for endorsers exists). A channel per counterparty
   group hides parties from other institutions but not from the ordering service, and multiplies channels.
2. **Data held only by the members** (R4, requirement a). If every member loses its copy, the data is gone. Posting
   encrypted data to the channel would close this and bring back key management.
3. **Logic identity** is by agreement and matching results, not by a code hash fixed in the definition.
4. **A platform change:** about 3,800 lines of Solidity rewritten in Go; tokens moved to Fabric or bridged from Besu.
5. **Version:** SmartBFT ordering is in Fabric 3.0; version 2.5 remains the long-term-support release.

## Sources

Read 2026-12-07; Fabric was not run.

- Fabric 3.0 release and SmartBFT, https://www.lfdecentralizedtrust.org/announcements/version-3.0-of-hyperledger-fabric-an-lf-decentralized-trust-project-now-available
- What's new in Fabric (2.5 long-term support, 3.0 BFT), https://hyperledger-fabric.readthedocs.io/en/latest/whatsnew.html
- Private data, https://hyperledger-fabric.readthedocs.io/en/release-2.4/private-data/private-data.html and
  https://hyperledger-fabric.readthedocs.io/en/release-2.0/private-data/private-data.html
- Collection definitions in the chaincode definition, https://github.com/hyperledger/fabric/blob/v2.2.9/docs/source/private-data-arch.rst
- Chaincode definition parameters, https://docs.oracle.com/en/database/other-databases/blockchain-enterprise/24.1/user/chaincode-life-cycle.html
- Private data purge, https://hyperledger.github.io/fabric-rfcs/text/0000-private_data_purge.html and
  https://github.com/hyperledger/fabric/releases?page=3
- Endorser identity visible to all nodes, https://iacr.org/news/item/25298
