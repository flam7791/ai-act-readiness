# Changelog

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
