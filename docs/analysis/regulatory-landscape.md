# Regulatory landscape for collateral on a shared ledger

Status: analysis, 2026-12-20. Scope: a production deployment of the prototype, mainly in the US. This is a
working summary, not legal advice. Each agency's role should be confirmed with counsel before it shapes the
design.

## 1. Question

Which government agencies and regulators would need to take part in this system if it went into production? Which
of them receive collateral data today, and which examine it?

## 2. Agencies by role

### 2.1 Agencies that would want to see deal data

| Agency | Why it is involved | Relevant rules and actions |
|---|---|---|
| CFTC | Margin for uncleared swaps (swap dealers); margin at FCMs and clearing houses | Reg. 23.156 eligible collateral; Staff Letter 25-39 tokenized collateral guidance (Dec 2025); tokenized collateral pilot program (Dec 2025); FAQs (Mar 2026): tokenized forms of eligible collateral can qualify for uncleared swaps if the holder gets the same legal and economic rights |
| Fed, OCC, FDIC | Margin rules for bank swap dealers; capital treatment of collateral received | Margin collateral rules consistent with the CFTC's (12 CFR 237, 45, 349); tokenized securities capital FAQs (Mar 2026): a bank counts tokenized collateral as financial collateral only with a perfected, first-priority security interest |
| SEC | Security-based swaps, broker-dealer custody, repo and securities lending, transfer agents | The tMMF record keeper in the design is a transfer agent |
| OFR (Treasury) | Repo market data | Daily collection of non-centrally cleared bilateral repo; matters only if repo flows run on the network |

### 2.2 Agencies that decide whether the system can operate

| Agency | Why it is involved |
|---|---|
| FSOC and Fed | A shared chain settling collateral among several banks could be a financial market utility. Designation would put the operator under federal supervision and the CPMI-IOSCO principles for financial market infrastructures. This affects the shared-chain design the most. |
| NYDFS, OCC | Licensing of stablecoin issuers (tUSD) and trust-company custodians |
| Bank of England, PRA, FCA | Cross-border deals. The Bank of England named tokenised collateral a 2026 priority and said it would consult on CCP acceptance of tokenised collateral; Digital Securities Sandbox |
| ESMA and national authorities (EU) | EMIR margin rules for EU counterparties |
| Data-protection authorities | Personal data on the ledger (R17) |

## 3. What agencies receive or examine today

### 3.1 Regular reports that include collateral data

| Agency | Report | Frequency | Collateral content |
|---|---|---|---|
| CFTC, through swap data repositories (e.g. DTCC) | Part 45 swap data, continuation data | Per event and daily | Initial and variation margin posted and collected, currency, collateral portfolio code |
| OFR | Non-centrally cleared bilateral repo (live since Dec 2024); centrally cleared repo (since 2019) | Daily | Trade and collateral information for each repo |
| Fed, shared with OCC and FDIC | FR 2052a liquidity monitoring | Daily for the largest banks | Repo, securities lending, collateral swaps, margin loans, collateral disputes; collateral class, value, encumbrance type |
| SEC, through FINRA | Rule 10c-1a securities lending | Not live: compliance dates postponed again in Dec 2025; narrowing proposed in Dec 2026 | Loan terms including collateral type |
| EU and UK authorities | EMIR margin reporting; SFTR | Daily | Margin and collateral on derivatives, repo and securities lending |

### 3.2 Examination

| Examiner | For | Type | Collateral focus |
|---|---|---|---|
| NFA | CFTC | Cyclical swap dealer exams; investigations outside the cycle | Capital and margin among common findings; initial margin models filed with NFA |
| SEC | Security-based swap dealers | Exams, often longer than NFA's | Margin and custody |
| Fed, OCC | Largest banks | Continuous on-site supervision; ad hoc data requests (Fed can run up to 10 ad hoc daily liquidity collections) | Collateral, margin, liquidity |
| FINRA | Broker-dealers | Cyclical exams | Securities lending collateral |

## 4. Implications for the design

1. **The regulator is a set, not one key holder.** The regulators for a deal depend on the members' entity types,
   the agreement type and the jurisdiction. Each may be entitled to different fields.
2. **The header key adds little content.** CFTC, OFR and the Fed already receive amounts and collateral detail
   through reports. The header (parties, agreement type, event types) is less than that. Its use is a completeness
   check: every step on the chain should have a matching report.
3. **The chain can be the source of reports.** CDM Digital Regulatory Reporting already generates CFTC and EMIR
   reports from CDM events. Deal streams could feed it.
4. **Examiners request records from the bank.** R14 (one party proves a deal's history alone) and the arbitrator
   and verifier tool (phase 2.3) give a bank a verifiable extract to hand to an exam team.
5. **Regulators rarely run nodes.** Each agency would have to agree to receive a header key.

## 5. Open items

1. Production scope: US bilateral OTC margin (CSA) only, or also repo and securities lending, or cross-border. The
   agency list follows from it.
2. Replace the single regulator key in section 13 of the privacy design with a per-deal list, with header fields
   per agency.
3. Legal analysis of whether the network operator would be a financial market utility; it affects who can run
   validators.
4. Present the header key as a completeness check and leave content to existing reports.
5. Generate CFTC Part 45 collateral fields from deal streams through DRR in the prototype.
6. Describe the verifier tool as an examiner tool as well.
7. Whether to approach the CFTC through its tokenized collateral pilot first.

## 6. Sources

Read 2026-12-20.

- CFTC Part 45, definition of collateral data: https://www.ecfr.gov/current/title-17/chapter-I/part-45
- CFTC Staff Letter 25-39 and pilot program: https://www.cadwalader.com/uploads/cfmemos/9b21190edbe7802cb95e70a89c27cdad.pdf
- CFTC FAQs on crypto assets and tokenized collateral (Mar 2026): https://www.morganlewis.com/pubs/2026/03/crypto-clarity-cftc-faqs-clarify-use-of-crypto-assets-by-registrants-and-registered-entities-part-2
- CFTC GMAC report on DLT for derivatives collateral: https://cftc.gov/media/11581/GMAC_DAM_UseofDLTasDerivativesCollateral_112124/download
- Capital treatment of tokenized securities (Davis Polk): https://www.davispolk.com/index%2ephp/print/pdf/node/116066
- OFR non-centrally cleared bilateral repo: https://www.financialresearch.gov/the-ofr-blog/2025/12/04/sizing-us-repo-market/ and https://www.law.cornell.edu/cfr/text/12/1610.11
- OFR data collections: https://www.financialresearch.gov/data/collections/
- FR 2052a supporting statement: https://federalreserve.gov/reportforms/formsreview/fr%202052a%20omb%20ss_final.pdf
- SEC Rule 10c-1a delays: https://www.orrick.com/en/Insights/2025/12/SEC-Further-Delays-Securities-Lending-and-Short-Position-Reporting-Compliance and proposed amendments: https://www.sidley.com/zh-hans/insights/newsupdates/2026/12/sec-proposes-to-significantly-narrow-securities-loan-reporting-rule
- NFA swap dealer exam findings (2026): https://www.nfa.futures.org/members/member-resources/files/presentations/2026-member-workshop-exam-prep-common-findings.pdf
- NFA margin model filing: https://www.nfa.futures.org/members/sd/regulatory-obligations/sd-filing-requirements.html
- SEC and NFA exam comparison (KPMG): https://kpmg.com/us/en/articles/2025/insights-recent-sbsd-sd-examinations.html
- Bank of England 2026 priorities: https://www.bankofengland.co.uk/speech/2025/january/sasha-mills-speech-at-the-tokenisation-summit
- UK tokenisation feedback statement (PwC summary): https://www.pwc.co.uk/industries/financial-services/understanding-regulatory-developments/authorities-accelerate-wholesale-tokenisation.html
