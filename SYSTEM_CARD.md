# System card: ai-act-readiness

| | |
|---|---|
| Type | Rule-based screening of an AI portfolio against the EU AI Act |
| Model | The code is deterministic, has no dependencies, makes no model or network call and runs offline. |
| Stage | Prototype on synthetic data; [OPERATIONS.md](OPERATIONS.md) is a sample operating model |

## Intended use

Give an AI governance lead, counsel and an executive committee a proposed category, obligations,
dates and evidence gaps for each AI use case, with the provisions behind them.

## Out of scope

- Legal advice or a statement of compliance
- General-purpose AI model duties and AI in regulated products (Annex I)
- Data-protection assessment

## Data

The portfolio is synthetic. Real use needs a register of use cases, not personal data.

## How it can fail

- **The reading of the law is wrong or out of date.** It was: v0.1.0 passed 26 of 40 cases written
  from the Act. Rules carry the date they were checked, and application dates were re-checked from
  secondary sources, not on EUR-Lex.
- **The owner answers the screening wrongly.** The tool cannot tell; it shows the answers beside
  each result so that a reviewer can.
- **An exception is not modelled**, such as emotion recognition for medical or safety reasons, or
  whether safeguards against prohibited content are adequate.
  [docs/legal-basis.md](docs/legal-basis.md) lists the readings counsel should confirm.

## Evaluation

40 cases written from the Act, a gate in CI: 40 of 40 for v0.2.0, a regression result on the cases
it was fixed against. 27 tests cover the product stories. A reader using the
screening guide agreed with the Commission on 63 of 66 of its own examples (50 without the guide);
the reader was a model, not a person. See [evals/EVALS.md](evals/EVALS.md).

## Human oversight

Every category is a proposal for counsel. A derogation claim always goes to legal review. The
committee decides what to stop, fund or complete.

## Running without a commercial API

Nothing to configure: there is no model in this version.
