# Changelog

## v0.4.0 - 2026-12-23

- **Added:** a [demo page](https://flam7791.github.io/ai-act-readiness/) that runs this repository's own code in the browser. CI tries every option of every control.
- **Added:** `examples/northwind`, this tool's chapter in a [story shared by six tools](https://github.com/flam7791/governed-ai-platform/tree/main/northwind), each using what the others produced.
- **Changed inside, same results:** the longest functions are split into named steps. Old and new code gave the same answer in 8,750 comparisons. CI now checks style, types and a complexity limit.
- README: the same short opening as every other project here: the problem, a picture, the result.

## v0.3.0 - 2026-12-23

The rules are unchanged: the same answers give the same categories as v0.2.0.

- **Added:** a [screening guide](docs/screening-guide.md) that explains each question in plain language, with what falls inside and outside each area (US-16). It follows the Commission's guidelines, one of them still a draft.
- **Added:** 66 of the Commission's own examples as an evaluation, answered by readers who had not seen the verdicts. Agreement rose from 50 to 63 with the guide, and answers milder than the Commission's fell from 10 to 1. The recorded answers are a gate in CI.
- **Fixed:** the sample's staff assistant (UC07) was answered as not talking to people and not generating text. It does both, so it is now under transparency obligations, with none falling on the deployer.
- **Fixed:** the README and the discovery said the Commission's high-risk guidelines were due in 2027. A draft was published on 19 May 2026 and the final version was announced for the end of 2026.

## v0.2.0 - 2026-12-22

Classifications change for some inputs: re-run any portfolio screened with v0.1.0.

- **Fixed:** emotion recognition outside work and education is high-risk under Annex III, point 1(c), not a transparency duty only.
- **Fixed:** a blank (`null`), a word in a yes/no field or an unknown emotion-recognition code gives insufficient information. v0.1.0 read them as "no" or "yes".
- **Fixed:** the fundamental rights impact assessment covers Annex III point 5(a), and any other point except 2 when the new optional answer `public_service_deployer` is true.
- **Added:** the two prohibitions applicable since 2 December 2026 (Art. 5(1)(ba) and (bb)), with their own date; `emotion_recognition: education`.
- **Added:** an evaluation of 40 cases written from the Act, run in CI, with the v0.1.0 result (26/40) recorded.
- System card; `aief check --strict` in CI, so the repository is held to the portfolio's engineering standards.
- Repository hygiene, no behaviour change: Dependabot for GitHub Actions and Python dependencies; actions/checkout and actions/setup-python at v7, as in the platform repositories; SECURITY.md and CITATION.cff; AGENTS.md for coding agents.

## v0.1.0 - 2026-11-04

First public version: the MVP and its product and team pack.

- Screening that refuses to classify on missing or unknown answers (US-01)
- Prohibited practices, Annex III high-risk uses with provider and deployer obligations and the FRIA, Art. 6(3) derogation claims routed to counsel, Art. 50 transparency duties with transitional dates (US-02 to US-06)
- Rules from Regulation (EU) 2024/1689 as amended by Regulation (EU) 2026/1744, in one versioned file, dates checked 4 November 2026
- Evidence checks, red / amber / green status, AI literacy coverage by role group (US-07 to US-09)
- Executive readiness pack in Markdown and JSON, decisions first (US-10); sample portfolio for a fictional insurer (US-11)
