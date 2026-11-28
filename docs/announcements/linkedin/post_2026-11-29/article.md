---
platform: linkedin
format: article
date: 2026-11-29
url:
title: "CDM Collateral at FINOS: tokenized collateral workflows in CDM on a permissioned ledger, and how the project was recorded"
cover: images/cover.png
announces: "the CDM Collateral prototype at FINOS, how konspekt recorded its decisions, and what it has built so far"
assets:
  - file: images/cover.png
    source: docs/announcements/linkedin/post_2026-11-29/images/cover.html (the five diagrams of docs/analysis/diagrams/)
    alt: Collage of the five collateral flow diagrams (ISDA CSA margin, repo under the GMRA, securities lending under the GMSLA, triparty, CCP margin) with the title CDM Collateral at FINOS
  - file: images/graph.png
    source: konspekt view, pop-out graph centered on task-linkedin-post-2026-11-29, depth all (see images/CAPTURE.md)
    alt: The whole cdm-collateral konspekt graph, 291 entities and 468 edges, centered on the task for this article, with its parent task and the Adoption goal
---

<!--
LinkedIn Articles do not import Markdown. Open article.html in a browser, copy it, and paste it into the Article
editor; set the cover with the cover button and insert images by hand.
-->

# CDM Collateral at FINOS: tokenized collateral workflows in CDM on a permissioned ledger, and how the project was recorded

## The project

The FINOS Common Domain Model (CDM) is the industry's machine-readable model of trades, agreements and lifecycle
events. It describes collateral agreements and the eligibility of collateral in detail. It has no function, business
event or primitive instruction that creates or processes a margin call, a response, a dispute, a transfer or a
balance update. The [CDM Collateral Working Group](https://cdm.finos.org/docs/cdm-collateral-wg/) listed "margin call steps, issuance and response" as a workflow area
where CDM may help, at its meeting of 30 July 2024
([finos/common-domain-model#3030](https://github.com/finos/common-domain-model/issues/3030)).

CDM Collateral ([finos-hack/cdm-collateral](https://github.com/finos-hack/cdm-collateral)) is a prototype, built in
collaboration with FINOS, that asks whether CDM can carry the collateral workflow between counterparties: margin calls,
responses, proposals, settlement, substitution, return and default. Its first audience is FINOS CDM and the CDM
Collateral Working Group.

The ledger choices came from published industry work:

- ISDA, [Assessing Tokenized Money Market Funds as Eligible Collateral Under the ISDA CSA](https://www.isda.org/2026/10/06/assessing-tokenized-money-market-funds-as-eligible-collateral-under-the-isda-csa/)
  (October 2026);
- GDF and ISDA, [Unlocking Capital with U.S. Tokenized Money Market Funds for Collateral Mobility](https://www.gdf.io/resources/unlocking-capital-with-u-s-tokenized-money-market-funds-for-collateral-mobility/)
  (July 2026), whose sandbox settled margin calls on several ledgers with CDM defining the agreement terms;
- ISDA, [Digital Assets and Derivatives: Where Next](https://www.isda.org/a/ClkiE/Digital-Assets-and-Derivatives-Where-Next.pdf);
- ISDA and Tokenovate, [a taskforce to develop a smart contract framework within the CDM](https://www.isda.org/2025/10/21/isda-and-tokenovate-launch-taskforce-to-develop-smart-contract-framework-within-the-cdm/)
  (October 2025);
- the Intelligence Economy Institute, [Digital Assets Have Standards](https://intelligenceconomy.org/research/digital-assets-have-standards);
- DTCC, [Tokenization Service: Scope at Launch](https://communications.dtcc.com/rs/669-QIL-921/images/DTCC%20Tokenization%20Service%20At-a-Glance.pdf),
  which launches on Canton and on DTCC's private Hyperledger Besu network.

None of these documents prescribes a ledger. The prototype runs on Hyperledger Besu, with a ledger-neutral interface
that a second ledger such as Canton would implement. Each participant runs its own stack: a console, a workflow
service, a ledger gateway and its own Besu validator. CDM is the data layer between the off-chain services and the
on-chain contracts. The chain holds each margin call's state, amounts and the hash of its CDM document; the documents
themselves move between the two parties through a content-addressed store.

The work started with analysis. Before any code, each collateral capability was scored against CDM release 7.6.0 on an
evidence scale, with a file citation for every score, for five agreement families: the ISDA credit support documents,
repo (GMRA), securities lending (GMSLA), triparty and CCP margin. Standards and taxonomy inventories followed. The
result is a gap register; every extension built later points back to a gap, and every gap to a scored cell.

## How konspekt recorded the project

The project was built with an AI coding agent, Claude Code, and a single human owner. To keep the decisions
reviewable, the repository adopted [konspekt](https://github.com/finos-labs/konspekt), a standard for keeping a
project's goals, tasks, decisions and findings as a typed graph in the repository next to the code.

The rules it ran under:

- **Every conversation is bound to an entity.** A session starts by reading the graph and attaching to a goal, task or
  investigation, so every record it writes names what it belongs to.
- **The agent proposes, the human accepts.** What the agent finds or suggests is written as proposed. Only a human
  acceptance, kept as a verbatim excerpt of the conversation, makes it accepted. Every review and status change is a
  row in a transitions log with its time and source.
- **Every commit is bound to the graph.** Each commit that changes code or documents names its entity, and an audit
  checks this before each push and in CI.
- **Sessions hand over through checkpoints.** A checkpoint records the binding and the open items, so work moved
  between the command line on the project owner's machine and cloud sessions without depending on either tool's memory.

As of 28 November the graph holds 9 goals, 140 tasks, 63 architecture decision records, 34 notes (facts, assumptions
and constraints), 31 artifacts, 468 edges, 1,664 recorded transitions and 282 verbatim source excerpts.

![The whole cdm-collateral konspekt graph: 291 entities and 468 edges, centered on the task for this article](images/graph.png)

Because of the graph, the project's history can be written from its records. The
[project narrative](https://github.com/finos-hack/cdm-collateral/blob/main/docs/presentations/project-narrative.md)
tells the story from 14 October to 28 November with a record ID for each claim, including the decisions that were
reversed on evidence: Python gave way to Java after a one-day spike passed CDM's full validation, and an off-chain
dispute design gave way to margin call state on-chain. Where CDM or the ISDA text leaves a business rule undefined, the
prototype implements an interim reading, labels it, and records the question for a subject-matter expert.

The adoption also ran back to konspekt: problems found while using its setup kit were recorded as tasks and reported
to the konspekt project.

## What the project has built

- **47 workflows in five agreement families**, from the ISDA CSA margin cycle (issue, respond, dispute, propose,
  settle, substitute, return, close-out, interest, amendment, cancellation, netting, allocation and reconciliation) to
  repo, securities lending, triparty repo and CCP clearing with a member default.
- **A running stack** of four Besu validators and the CCP's node, eleven Solidity contracts, a ledger gateway and a
  collateral service per participant, and a React console with a view for each party. 57 end-to-end specs drive the consoles
  against the running stack.
- **A CDM extension in Rune** on CDM 7.7.0, built with CDM's own Java toolchain, with 332 tests. CDM itself is not
  edited.
- **Tokenized collateral as it exists on its ledger:** a token carries its ISIN or CUSIP, its ISO 24165 DTI, its
  network and contract, and which record is legally authoritative. A registered token moves only when its record keeper
  confirms the register update, and a party refuses a token whose provenance path to its documents is not complete.
- **Analysis for the Working Group:** 41 gaps in CDM (21 closed, 8 partial), 30 CDM defects with file and line (16
  fixed in the extension), and 229 open questions for subject-matter experts in 40 topics, each with the interim
  decision the prototype uses.

The demo, the questions for subject-matter experts and the gap register are published at
[finos-hack.github.io/cdm-collateral](https://finos-hack.github.io/cdm-collateral/).

We are looking for collateral subject-matter experts to review the interim decisions and answer the open questions,
and for partners interested in taking the prototype further.
