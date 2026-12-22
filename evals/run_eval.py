"""Evaluate the classifier on cases written from the Act, not from the code.

    python evals/run_eval.py                 # print the result; exit 1 if any case fails
    python evals/run_eval.py --out FILE.json # also record it

Each case in cases.jsonl gives the screening answers, the category and obligations expected, and
the provision the expectation rests on. The unit tests prove the stories; these cases ask whether
the reading of the law is right.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))

from ai_act_readiness import __version__  # noqa: E402
from ai_act_readiness.classify import (DEROGATION, HIGH_RISK, INSUFFICIENT, MINIMAL, PROHIBITED,  # noqa: E402
                                       TRANSPARENCY, classify)

NAMES = {PROHIBITED: "prohibited", HIGH_RISK: "high-risk", DEROGATION: "derogation",
         TRANSPARENCY: "transparency", MINIMAL: "minimal", INSUFFICIENT: "insufficient"}
# How strict each answer is. Proposing something milder than the Act is the expensive error.
STRICTNESS = {"minimal": 0, "transparency": 1, "derogation": 2, "high-risk": 3, "prohibited": 4}


def check(case: dict) -> dict:
    res = classify({"id": case["id"], **case["answers"]})
    want, got = case["expect"], NAMES[res.category]
    due = {o.id: o.due.isoformat() for o in res.obligations}
    problems = []
    if got != want["category"]:
        problems.append(f"category {got}, expected {want['category']}")
    problems += [f"{o} missing" for o in want.get("has", []) if o not in due]
    problems += [f"{o} should not apply" for o in want.get("has_not", []) if o in due]
    problems += [f"{o} due {due[o]}, expected {d}" for o, d in want.get("due", {}).items() if o in due and due[o] != d]
    # A category proposed where the answers do not support one counts as too mild as well.
    expected = 5 if want["category"] == "insufficient" else STRICTNESS[want["category"]]
    milder = got != "insufficient" and STRICTNESS[got] < expected
    return {"id": case["id"], "title": case["title"], "expected": want["category"], "got": got,
            "passed": not problems, "too_mild": milder, "problems": problems}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cases", type=Path, default=HERE / "cases.jsonl")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args(argv)
    cases = [json.loads(x) for x in a.cases.read_text(encoding="utf-8").splitlines() if x.strip()]
    rows = [check(c) for c in cases]
    failed = [r for r in rows if not r["passed"]]
    summary = {"version": __version__, "cases": len(rows), "passed": len(rows) - len(failed),
               "too_mild": sum(r["too_mild"] for r in rows)}
    print(f"ai-act-readiness {__version__}: {summary['passed']}/{summary['cases']} cases pass; "
          f"{summary['too_mild']} answer(s) milder than the Act")
    for name, n in Counter(r["expected"] for r in rows).items():
        ok = sum(r["passed"] for r in rows if r["expected"] == name)
        print(f"  {name:13} {ok}/{n}")
    for r in failed:
        print(f"FAIL {r['id']} {r['title']}: {'; '.join(r['problems'])}")
    if a.out:
        a.out.parent.mkdir(parents=True, exist_ok=True)
        a.out.write_text(json.dumps({**summary, "failures": failed}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 1 if failed or not rows else 0


if __name__ == "__main__":
    sys.exit(main())
