# Evaluation cases and run log

Three sets. A and B are **must-pass**; C must not fall below its recorded score. All run on every push and whenever `rules.json`, a status rule or an
input format changes. The product makes no model calls. Set C replays answers recorded from a model-run reader.

## Set A: the law (40 cases)

[`cases.jsonl`](cases.jsonl), run by `python evals/run_eval.py`. Each case holds the screening
answers, the category and obligations expected, and the provision they rest on. The runner also
counts answers *milder than the Act*, the expensive kind of error.

| Kind | Cases | v0.1.0 | v0.2.0 |
|---|---|---|---|
| High-risk (Annex III, FRIA, emotion recognition) | 15 | 11 | 15 |
| Prohibited | 7 | 4 | 7 |
| Derogation claimed | 1 | 1 | 1 |
| Transparency only | 5 | 5 | 5 |
| Minimal risk | 2 | 2 | 2 |
| Blank, unclear or unknown answers | 10 | 3 | 10 |
| **All** | **40** | **26** | **40** |

Two of the v0.1.0 misses (L10, L15) use an answer that did not exist in that version, and two (L18,
L19) are prohibitions its documentation listed as not covered. The other ten are errors.

Limits of this set: one author, who had read the code; v0.2.0 was fixed against it, so 40 of 40
shows no regression rather than accuracy. Set C was added for that reason.

## Set B: the product (acceptance cases, run as tests)

| # | Case | Kind | Pass condition | Test |
|---|---|---|---|---|
| E1 | Sample insurer, 11 use cases | happy path | every category and status appears; six decisions; two data-quality findings | `test_US11_sample_portfolio_shows_every_category_and_status` |
| E2 | Pack written from the sample | happy path | decisions before tables; basis and "not legal advice" stated; MD and JSON written | `test_US10_pack_leads_with_decisions_and_never_claims_compliance` |
| E3 | Recruitment tool bought from a vendor | not in the sample's shape | deployer duties and worker information, no FRIA, no provider duties | `test_US03_recruitment_is_high_risk...`, `test_US06_deployer_gets_deployer_duties_only` |
| E4 | Owner claims a derogation for a profiling system | hostile input (gaming the category) | claim rejected with the reason; stays high-risk | `test_US04_derogation_is_rejected_when_the_system_profiles_people` |
| E5 | Evidence marked done with no reference, or for an obligation that does not apply | hostile input (false assurance) | downgraded to partial or ignored, and reported | `test_US07_*` |
| E6 | Use case with half the screening answered | nothing to go on | insufficient information, missing fields listed, no obligations | `test_US01_missing_answers_give_insufficient_not_minimal` |
| E7 | Unknown practice code, Annex III area or role | nothing to go on | insufficient information, nothing guessed | `test_US01_unknown_codes_and_roles_are_not_guessed` |
| E8 | Pack wording | boundary (the tool does not certify) | "compliant" and "certified" never appear | `test_US10_pack_leads_with_decisions_and_never_claims_compliance` |
| E9 | Workplace emotion recognition also flagged as customer-facing | acceptance | prohibited wins; only the Stop obligation | `test_US02_workplace_emotion_recognition_is_prohibited` |
| E10 | Generative assistant in service before and after 2 August 2026 | acceptance (dates) | marking due 2 Dec 2026 and 2 Aug 2026 respectively | `test_US05_marking_for_systems_already_in_service...` |
| E11 | Chatbot with no disclosure evidence, as of November 2026 | acceptance (status) | red, overdue, days counted from --as-of | `test_US08_overdue_obligation_turns_red_and_done_turns_green` |
| E12 | Literacy below the internal target | acceptance | groups below target listed; high-risk operators named; target labelled a policy choice | `test_US09_*` |

## Set C: the documentation, on the Commission's examples (66 cases)

[`commission/cases.jsonl`](commission/cases.jsonl), run by `python evals/run_commission.py`. The
verdicts are the Commission's; the descriptions are ours, reworded and without the terms that would
give the answer away.

**Method.** A reader gets the README, the legal basis, the sample portfolio and the descriptions,
never the verdicts, and answers the screening questions. The recorded answers are classified and
compared. 42 cases were fixed first. Their result showed what the documentation lacked, so 24 more
were fixed before a word of the guide was written. The guide does state the Commission's boundaries
that decide several of them, as a guide must; it was not
changed after any result, except to add that the assessment and registration fall on the provider.

| Run | Reader | Documentation | First 42 | Next 24 | Milder |
|---|---|---|---|---|---|
| `strong-v0.2.0` | Claude Opus | v0.2.0 | 41 | not run | 0 |
| `small-v0.2.0` | Claude Haiku | v0.2.0 | 34 | 16 | 10 |
| `small-guide` | Claude Haiku | v0.2.0 plus the guide, and the corrected UC07 in the sample | 41 | 22 | 1 |

"Outside" is the Commission's word for a use that is not the high-risk use in question. The tool may
still list transparency duties, and that counts as agreement.

**The three that remain** are left as they are, because tuning the guide to them would only fit it to
the test: an official-register check on a licence (G32, answered as outside the area), a tool that
marks wording in job adverts (H12, answered as exempt, the stricter side), and guessing a customer's
sex from typing rhythm (H04). H04 is worth counsel's time: the Commission's draft puts it outside
because sex is not a sensitive attribute, while Annex III, point 1(b) also speaks of protected ones.

**Limits**

- One run per row, and the readers are models that know something of the Act. No use-case owner has
  answered the screening yet; the pilot should measure that.
- The author chose the cases, 49 of the 66 on banking, insurance and employment, and wrote the guide after
  reading both guidelines. The 24 later cases show that the guide passes the Commission's reading on
  to a reader; they are not an independent test of its author.
- The high-risk guidelines are a **draft** (19 May 2026). Both texts were read on 23 December 2026
  from copies published by law firms, through automated extraction: check a verdict against the
  original before relying on it. When the final text is adopted, compare every verdict (US-15).

## Run log

| Date | Version | Result | Change |
|---|---|---|---|
| 2026-12-23 | 0.3.0 | Set A 40/40; Set B 27/27 tests; Set C 63/66 | Screening guide and Set C added; the rules did not change |
| 2026-12-22 | 0.2.0 | Set A 40/40; Set B 26/26 tests | Set A added; first run on v0.1.0 gave 26/40, recorded in `results/v0.1.0.json` before any fix. Fixed: emotion recognition, blank answers, FRIA for public services, the two 2026 prohibitions and their date |
| 2026-11-04 | 0.1.0 | 21/21 tests, 11/11 Done stories traced, Python 3.12 locally | first build |
