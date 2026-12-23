# AI Act readiness: Northwind Group (fictional bank and insurer)

As of 2026-11-30. Rules: Regulation (EU) 2024/1689 (AI Act) as amended by Regulation (EU) 2026/1744 (Digital Omnibus on AI, in force 27 July 2026); dates checked 2026-12-22.

> Classification proposals for legal review, not legal advice. Every line below shows the screening answers and articles it rests on, so it can be challenged.

## Decisions for the executive committee

1. **Stop or redesign** UC03 (Contact-centre voice coaching): the screening matches a prohibited practice, applicable since 2 February 2025.
2. **Close overdue obligations now:** UC08 TR-INTERACT (Art. 50(1)), TR-MARKING (Art. 50(2)).
3. **Fund the high-risk programme:** 2 systems, 14 of 19 obligations open, first due 2 December 2027 (12 months left).
4. **AI literacy:** 1 role group below the 80% internal target, including staff who operate high-risk systems (Recruiters and hiring managers 37%).

## Portfolio at a glance

8 use cases: 1 prohibited, 2 high-risk, 5 transparency obligations. Status: 2 red, 2 amber, 4 green.

| Use case | Unit | Role | Proposed category | Status | Open obligations | Next due |
|---|---|---|---|---|---|---|
| UC03 Contact-centre voice coaching | Retail Bank | deployer | prohibited | RED | 1 of 1 | 2025-02-02 |
| UC08 Briefing assistant | Executive Office | provider and deployer | transparency obligations | RED | 2 of 2 | 2026-08-02 |
| UC05 CV screening | Human Resources | deployer | high-risk | AMBER | 4 of 4 | 2027-12-02 |
| UC07 Life underwriting score | Insurance | provider and deployer | high-risk | AMBER | 10 of 15 | 2027-12-02 |
| UC01 Customer email drafting | Retail Bank | provider and deployer | transparency obligations | GREEN | 0 of 2 | - |
| UC02 Claims file summariser | Insurance | provider and deployer | transparency obligations | GREEN | 0 of 2 | - |
| UC04 Service-desk assistant | Group Technology | provider and deployer | transparency obligations | GREEN | 0 of 2 | - |
| UC06 Payments investigation agent | Retail Bank | provider and deployer | transparency obligations | GREEN | 0 of 2 | - |

## AI literacy (Art. 4)

Since the 2026 amendment, Art. 4 asks providers and deployers to take measures supporting AI literacy and does not require a guaranteed level. The coverage target (--literacy-target) is the organisation's own policy choice, not a legal threshold.

| Role group | In scope | Completed | Coverage | Operates high-risk AI | Measures |
|---|---|---|---|---|---|
| Customer advisers | 60 | 52 | 87% | no | e-learning and practice hour |
| Life underwriters | 28 | 26 | 93% | yes | workshop with the model owner |
| Recruiters and hiring managers | 30 | 11 | 37% (below target) | yes | e-learning |
| Payments investigators | 24 | 21 | 88% | no | workshop |
| **All** | 142 | 110 | 77% | | |

## Use case detail

### UC01 Customer email drafting: transparency obligations (GREEN)

Drafts replies to customer emails; an adviser edits and sends every one.

- No prohibited practice and no Annex III use in the screening answers.
- The system interacts directly with people.
- The system generates synthetic content.

| Obligation | Article | Due | Evidence | Days left |
|---|---|---|---|---|
| TR-INTERACT Tell people they are interacting with an AI system | Art. 50(1) | 2026-08-02 | done (Release notes, August 2026) | - |
| TR-MARKING Machine-readable marking of synthetic output | Art. 50(2) | 2026-08-02 | done (Release notes, August 2026) | - |

### UC02 Claims file summariser: transparency obligations (GREEN)

Summarises motor claim files for the handler, who decides.

- No prohibited practice and no Annex III use in the screening answers.
- The system interacts directly with people.
- The system generates synthetic content.

| Obligation | Article | Due | Evidence | Days left |
|---|---|---|---|---|
| TR-INTERACT Tell people they are interacting with an AI system | Art. 50(1) | 2026-08-02 | done (Release notes, August 2026) | - |
| TR-MARKING Machine-readable marking of synthetic output | Art. 50(2) | 2026-08-02 | done (Release notes, August 2026) | - |

### UC03 Contact-centre voice coaching: prohibited (RED)

Scores advisers' mood from their voice on calls and sends team leaders coaching tips.

- Emotion recognition at the workplace is prohibited (Art. 5(1)(f)), unless for medical or safety reasons, which the screening does not record.

**Next:** Stop the use, or redesign it so the prohibited element is removed; record the decision.

| Obligation | Article | Due | Evidence | Days left |
|---|---|---|---|---|
| PROHIB Stop or redesign: prohibited practice | Art. 5 | 2025-02-02 | missing | -666 (overdue) |

### UC04 Service-desk assistant: transparency obligations (GREEN)

Answers service-desk questions from the technical manuals, with the page cited.

- No prohibited practice and no Annex III use in the screening answers.
- The system interacts directly with people.
- The system generates synthetic content.

| Obligation | Article | Due | Evidence | Days left |
|---|---|---|---|---|
| TR-INTERACT Tell people they are interacting with an AI system | Art. 50(1) | 2026-08-02 | done (Release notes, July 2026) | - |
| TR-MARKING Machine-readable marking of synthetic output | Art. 50(2); Art. 111(4) | 2026-12-02 | done (Release notes, July 2026) | - |

### UC05 CV screening: high-risk (AMBER)

Vendor tool that ranks applicants for recruiters.

- Use falls under Annex III, point 4(a).

**Next:** Fund and plan 4 open obligations, first due 2027-12-02.

| Obligation | Article | Due | Evidence | Days left |
|---|---|---|---|---|
| DEP-USE Use per instructions; assign competent human oversight | Art. 26(1)-(2) | 2027-12-02 | missing | 367 |
| DEP-MONITOR Monitor operation; keep logs at least six months | Art. 26(5)-(6) | 2027-12-02 | missing | 367 |
| DEP-WORKERS Inform workers' representatives and affected workers | Art. 26(7) | 2027-12-02 | missing | 367 |
| DEP-PERSONS Inform people subject to decisions; explanation on request | Art. 26(11), 86 | 2027-12-02 | missing | 367 |

### UC06 Payments investigation agent: transparency obligations (GREEN)

Investigates disputed payments; can freeze a card or recall a payment on its own.

- No prohibited practice and no Annex III use in the screening answers.
- The system interacts directly with people.
- The system generates synthetic content.

| Obligation | Article | Due | Evidence | Days left |
|---|---|---|---|---|
| TR-INTERACT Tell people they are interacting with an AI system | Art. 50(1) | 2026-08-02 | done (Release notes, September 2026) | - |
| TR-MARKING Machine-readable marking of synthetic output | Art. 50(2) | 2026-08-02 | done (Release notes, September 2026) | - |

### UC07 Life underwriting score: high-risk (AMBER)

Scores life-cover applicants and proposes a premium band; an underwriter confirms.

- Use falls under Annex III, point 5(c).
- As a deployer under point 5(a), 5(b) or 5(c), it needs a fundamental rights impact assessment before use (Art. 27).

**Next:** Fund and plan 10 open obligations, first due 2027-12-02.

| Obligation | Article | Due | Evidence | Days left |
|---|---|---|---|---|
| HR-RISK Risk management system | Art. 9 | 2027-12-02 | missing | 367 |
| HR-DATA Data and data governance | Art. 10 | 2027-12-02 | missing | 367 |
| HR-DOC Technical documentation | Art. 11, Annex IV | 2027-12-02 | done (Model file LU-07) | - |
| HR-LOG Automatic logging | Art. 12 | 2027-12-02 | done (Model file LU-07) | - |
| HR-INFO Instructions for use for deployers | Art. 13 | 2027-12-02 | missing | 367 |
| HR-OVERSIGHT Human oversight by design | Art. 14 | 2027-12-02 | done (Model file LU-07) | - |
| HR-ROBUST Accuracy, robustness and cybersecurity | Art. 15 | 2027-12-02 | missing | 367 |
| HR-QMS Quality management system | Art. 17 | 2027-12-02 | missing | 367 |
| HR-CONFORMITY Conformity assessment and EU declaration | Art. 43, 47 | 2027-12-02 | missing | 367 |
| HR-REGISTER Registration in the EU database | Art. 49(1) | 2027-12-02 | missing | 367 |
| HR-PMM Post-market monitoring | Art. 72 | 2027-12-02 | missing | 367 |
| DEP-USE Use per instructions; assign competent human oversight | Art. 26(1)-(2) | 2027-12-02 | done (Model file LU-07) | - |
| DEP-MONITOR Monitor operation; keep logs at least six months | Art. 26(5)-(6) | 2027-12-02 | done (Model file LU-07) | - |
| DEP-PERSONS Inform people subject to decisions; explanation on request | Art. 26(11), 86 | 2027-12-02 | missing | 367 |
| DEP-FRIA Fundamental rights impact assessment before first use | Art. 27 | 2027-12-02 | missing | 367 |

### UC08 Briefing assistant: transparency obligations (RED)

Prepares talking points and a first draft of briefing notes from internal documents.

- No prohibited practice and no Annex III use in the screening answers.
- The system interacts directly with people.
- The system generates synthetic content.

**Next:** Close overdue obligations now: TR-INTERACT, TR-MARKING.

| Obligation | Article | Due | Evidence | Days left |
|---|---|---|---|---|
| TR-INTERACT Tell people they are interacting with an AI system | Art. 50(1) | 2026-08-02 | missing | -120 (overdue) |
| TR-MARKING Machine-readable marking of synthetic output | Art. 50(2) | 2026-08-02 | missing | -120 (overdue) |

## Data quality

No issues found in the input files.

## Basis

Dates and article references are a reading of the consolidated text for a portfolio screening tool. They are not legal advice; confirm against EUR-Lex and with legal counsel.
