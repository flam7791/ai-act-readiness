# ai-act-readiness

[![CI](https://github.com/flam7791/ai-act-readiness/actions/workflows/ci.yml/badge.svg)](https://github.com/flam7791/ai-act-readiness/actions/workflows/ci.yml) [![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue.svg)](LICENSE) ![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)

**An AI Act readiness pack for an executive committee: which AI uses to stop, which obligations
are already late, what the high-risk programme needs, and where AI literacy falls short.**

> **Resumen en español.** Un informe de preparación para el Reglamento de IA de la UE dirigido al comité de dirección de una aseguradora: qué usos de la IA hay que detener, qué obligaciones ya están vencidas, qué exige el programa de alto riesgo y dónde falta formación. Cada clasificación muestra las respuestas y los artículos en que se apoya, para que los servicios jurídicos puedan revisarla. Se evalúa con 40 casos redactados a partir del Reglamento; la primera versión superó 26, y ese resultado está publicado junto a la corrección. También se contrasta con 66 ejemplos de las directrices de la Comisión: con la guía para responder al cuestionario, coincide en 63. Son propuestas, no asesoramiento jurídico.

![Decisions for the executive committee and the AI portfolio of the sample insurer](docs/img/example-output.png)

*Rendered from the committed [sample pack](docs/sample-report.md), synthetic data.*

An insurer's AI portfolio runs from underwriting scores to a staff assistant. The AI Act applies
in stages: prohibitions and AI literacy since February 2025, transparency duties since August
2026, and high-risk requirements for Annex III uses from December 2027, after the 2026
amendment. Life and health insurance pricing is named in Annex III. This MVP turns three exports
(the use-case portfolio with screening answers, an evidence log and literacy coverage) into a pack
that opens with the decisions the committee owns, and shows for every use case the answers and
articles each proposal rests on, so counsel can check it.

> Independent portfolio project. Northwind Assurance is fictional and every data row is synthetic.
> Classifications are proposals for legal review, not legal advice.

## Read it as a product case (about 10 minutes)

| Question | Where |
|---|---|
| What problem, for whom, and how sure are we? | [Discovery](docs/product/01-discovery.md): personas from the chief data and AI officer to use-case owners, four falsifiable hypotheses, what is not known |
| What exactly is built, and not built? | [PRD](docs/product/02-prd.md): goal, non-goals, requirements, status rules, success metrics, risks |
| Where does it go next, and when do we stop? | [Roadmap and pilot](docs/product/03-roadmap-and-pilot.md): two committee cycles, decision rules fixed before launch |
| Which choices could be questioned? | [Decision log](docs/product/04-decision-log.md): proposals not verdicts, derogations to counsel, literacy target as policy, never "compliant" |
| How does an owner answer the questions? | [Screening guide](docs/screening-guide.md): each question in plain language, what falls inside and what does not |
| Which articles and dates? | [Legal basis](docs/legal-basis.md): every rule with its article, role and application date, as amended in 2026 |
| What does a team get on day one? | [Team brief](docs/team/team-brief.md) with RACI, [backlog](docs/team/backlog.csv), [working agreement](docs/team/working-agreement.md), PR template |
| Is "done" real? | [Traceability](docs/team/traceability.md): every Done story is proved by a named test, and CI fails otherwise |
| How would it run in a pilot? | [OPERATIONS.md](OPERATIONS.md): release gate, monitoring, incident runbook |

## See it

The [full sample pack](docs/sample-report.md) opens like this:

> **Decisions for the executive committee**
>
> 1. **Stop or redesign** UC05 (Call-centre voice sentiment for agent coaching): the screening matches a prohibited practice, applicable since 2 February 2025.
> 2. **Close overdue obligations now:** UC04 TR-INTERACT (Art. 50(1)).
> 3. **Ask counsel to confirm the Art. 6(3) derogation** for UC08; plan as high-risk until it is confirmed.
> 4. **Fund the high-risk programme:** 3 systems, 31 of 34 obligations open, first due 2 December 2027 (13 months left).
> 5. **Complete the screening** for UC11 before it progresses: no category is proposed on missing answers.
> 6. **AI literacy:** 3 role groups below the 80% internal target, including staff who operate high-risk systems (Life and health underwriters 67%, Recruiters and hiring managers 32%).

The sample portfolio is built to show every answer the tool can give: a life and health
underwriting score that is high-risk and needs a fundamental rights impact assessment (UC01); a
premium-personalisation model whose owner claims it is only "preparatory", rejected because it
profiles people (UC09); a tariff checker whose narrow-task claim goes to counsel (UC08); a vendor
CV-screening tool with deployer duties only (UC06); voice sentiment analysis of call-centre agents,
which is prohibited (UC05); a customer assistant already late on telling people they are talking
to an AI (UC04); fraud signals that are not high-risk despite profiling (UC03); and a proposal with half its screening answered, which gets no category at all (UC11).

## Quick start

```bash
pip install -e ".[dev]"
ai-act-readiness classify --portfolio data/sample/portfolio.json
ai-act-readiness report --portfolio data/sample/portfolio.json --evidence data/sample/evidence.csv \
  --literacy data/sample/literacy.csv --as-of 2026-11-04 --out out
# open out/readiness-2026-11-04.md
pytest -q && python tools/trace.py
python evals/run_eval.py        # 40 cases written from the Act
python evals/run_commission.py  # 66 of the Commission's own examples
```

## How it works

```mermaid
flowchart LR
    P[portfolio.json<br/>screening answers] --> C{classify}
    R[rules.json<br/>articles and dates,<br/>owned by counsel] --> C
    C -- missing answers --> I[insufficient information]
    C --> O[obligations by role<br/>provider / deployer]
    E[evidence.csv] --> S{status}
    O --> S
    S --> K[pack: decisions first<br/>MD / JSON]
    L[literacy.csv] --> K
    K --> X((committee<br/>decides))
    K --> Q((counsel<br/>reviews))
```

| Proposed category | Rule (from the screening answers) |
|---|---|
| Prohibited | an Art. 5 practice, including emotion recognition at work or in education and the two practices added in 2026; overrides everything else |
| High-risk | an Annex III use, including any emotion recognition that is not prohibited, unless a derogation applies; a derogation never applies to profiling |
| Not high-risk, Art. 6(3) claimed | an Annex III use where the owner claims a derogation ground and there is no profiling: counsel decides |
| Transparency obligations | no Annex III use, but the system talks to people, generates content or publishes deep fakes |
| Minimal risk | none of the above, every question answered |
| Insufficient information | any question unanswered, blank or unclear, or any code unknown |

Status is red for a prohibited use or an obligation past its date without evidence, amber for open
obligations, a derogation in review or missing answers, green when every applicable obligation has
evidence with a reference.

## Evaluation: the reading of the law, tested separately

Tests written beside the code share its misreadings, so [40 cases](evals/cases.jsonl) were written
from the Act, each with the provision it rests on, and the released version was scored on them
before anything was fixed.

| Version | Cases passed | Answers milder than the Act |
|---|---|---|
| [0.1.0](evals/results/v0.1.0.json) | 26 of 40 | 10 |
| [0.2.0](evals/results/v0.2.0.json) | 40 of 40 | 0 |

What v0.1.0 got wrong, with all 21 of its tests green: emotion recognition outside work and schools
was classed as a transparency duty when it is high-risk (Annex III, point 1(c)); a blank or unclear
answer counted as "no", against the tool's own first rule; public bodies were not told they need a
fundamental rights impact assessment; and the two prohibitions applicable since 2 December 2026 were
missing. The 0.2.0 score is a regression result on the cases it was fixed against, not an estimate
of accuracy on new ones.

### The Commission's own examples, answered by someone else

The tool classifies answers, so a person who misreads a question gets a wrong category from a
correct rule. The Commission's guidelines describe hundreds of systems and say how each is
classified. [66 of them](evals/commission/cases.jsonl), retold in other words, went to a reader (a
model) who saw the documentation but not the verdicts.

| Reader | Documentation | All 66 | Milder than the Commission | 24 cases fixed before the guide was written |
|---|---|---|---|---|
| small model | v0.2.0 | 50 | 10 | 16 |
| small model | v0.2.0 plus the [screening guide](docs/screening-guide.md) | **63** | **1** | **22** |

Most misses had one cause: a tool that only helps with hiring or grading was answered as "not in this
area", when the Commission treats it as inside the area and exempt, which still calls for a written
assessment and registration by the provider. Nothing in the documentation said so. A strong model got 41 of the first
42 without the guide, so the guide matters most to the reader who knows the Act least. One run each,
no human readers yet, and the high-risk guidelines are a draft ([method and limits](evals/EVALS.md)).

## Design decisions

- **Proposals, not verdicts.** Every result carries the screening answers and articles behind it
  (D1); the pack never says "compliant" or "certified", and a test enforces it (D9).
- **A blank is not a "no".** Missing answers give insufficient information, not minimal risk (D2).
- **Derogations go to counsel.** The tool never accepts an Art. 6(3) claim, and rejects it where
  the system profiles people (D3).
- **The literacy target is policy, not law.** Since 2026, Art. 4 asks for measures, not a
  guaranteed level, and the pack says so (D4).
- **Rules in one versioned file**, readable by counsel, with the date it was checked (D5).

All entries: [decision log](docs/product/04-decision-log.md).

## Companion projects

[ai-adoption-tracker](https://github.com/flam7791/ai-adoption-tracker) gives the same kind of
committee the evidence to scale, iterate or stop each pilot; this repository answers the
regulatory question for the same portfolio. The use-case intake in
[ai-engineering-framework](https://github.com/flam7791/ai-engineering-framework) scores sensitivity
before anything is built. For a bank, [bank-agent-control-tower](https://github.com/flam7791/bank-agent-control-tower)
adds model-risk tiers, DORA provider concentration and agent permissions to the same screening.

## How it was built

Context first (a [build spec](docs/build-spec.md) and the discovery), then the loop the user
follows (screen, classify, gather evidence, decide), then acceptance criteria written before code,
then the build, then the tests: 26 of them, every one tied to a story. The
[evaluation](evals/EVALS.md) runs beside them on every push. The pilot operating model is
in [OPERATIONS.md](OPERATIONS.md); designed for a pilot, operated so far as a prototype on
synthetic data.

## Limitations

Intended use, failure modes and oversight are in the [system card](SYSTEM_CARD.md).

- The rules are a reading of the amended Act for screening a portfolio; they are not a substitute
  for counsel, and the Commission's guidelines on high-risk classification (draft of 19 May 2026, final version announced for the end of 2026) may change
  how the Art. 6(3) grounds are read.
- General-purpose AI model provider duties and the Annex I product route are out of scope (US-14).
- Discovery is assumption-led; no interviews were run for this portfolio version.
- Data protection is named where it meets the Act, not assessed.

## Author

Built by Flavio ([@flam7791](https://github.com/flam7791)), who works on enterprise AI adoption and
governance and builds AI automation for SMEs. Product artefacts and MVP by the author; the team
pack is what he would hand to a team taking it to pilot.
