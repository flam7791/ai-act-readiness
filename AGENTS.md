# AGENTS.md

Instructions for coding agents working in this repository.

## Commands

```bash
pip install -e ".[dev]"
pytest -q                          # acceptance tests, one or more per backlog story
python evals/run_eval.py           # 40 cases written from the Act; must all pass
python evals/run_commission.py     # the Commission's examples, recorded answers; must not fall
python tools/trace.py              # every Done story must have a test
ai-act-readiness classify --portfolio data/sample/portfolio.json
ai-act-readiness report --portfolio data/sample/portfolio.json --evidence data/sample/evidence.csv --literacy data/sample/literacy.csv --as-of 2026-11-04 --out out
python tools/scrub_check.py .
```

## Invariants nobody may weaken

1. Proposals, not verdicts: no output may say "compliant" or "certified" (D1, D9); the test that enforces it stays green.
2. A blank or unclear screening answer is insufficient information, never minimal risk (D2).
3. The tool never accepts an Art. 6(3) derogation claim and rejects it where the system profiles people (D3).
4. Rules live in one versioned file with the date they were checked (D5); a rule change updates that date and the decision log in the same PR.
5. Every new story gets a test; a story is Done only when `tools/trace.py` passes.
6. An expected answer in `evals/cases.jsonl` changes only with the provision it cites, never to make a failing case pass (D10).
7. A verdict in `evals/commission/cases.jsonl` changes only when the Commission's text does, and the recorded answers are never edited: re-run the reader instead.
8. No legal advice: outputs point to counsel for every decision.
