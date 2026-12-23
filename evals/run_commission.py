"""Do people who read the documentation reach the Commission's own verdicts?

    python evals/run_commission.py                 # print every recorded run
    python evals/run_commission.py --out FILE.json # also record the scores

commission/cases.jsonl holds 66 systems the Commission uses as examples, described in other words,
each with the verdict in its guidelines. A reader who saw the descriptions and the documentation,
but no verdict, answered the screening questions; the answers are recorded in commission/. This
script classifies the recorded answers, so it tests the documentation and the classifier together
and makes no model call. It exits 1 if the run with the guide falls below its recorded score.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))

from ai_act_readiness import __version__  # noqa: E402
from ai_act_readiness.classify import (DEROGATION, HIGH_RISK, INSUFFICIENT, MINIMAL, PROHIBITED,  # noqa: E402
                                       TRANSPARENCY, classify)

# "outside" is the Commission's word for "not this high-risk use"; transparency duties may still apply.
VERDICT = {PROHIBITED: "prohibited", HIGH_RISK: "high-risk", DEROGATION: "exempt",
           TRANSPARENCY: "outside", MINIMAL: "outside", INSUFFICIENT: "none"}
STRICTNESS = {"none": -1, "outside": 0, "exempt": 1, "high-risk": 2, "prohibited": 3}
GATE = {"run": "small-guide", "agree": 63, "milder": 1}


def read(path: Path) -> list[dict]:
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]


def score(answers: list[dict], cases: dict[str, dict]) -> dict:
    rows = []
    for a in answers:
        c = cases[a["id"]]
        got = VERDICT[classify({"id": a["id"], **a["answers"]}).category]
        rows.append({"id": a["id"], "verdict": c["verdict"], "got": got, "new": not c["seen_before_guide"]})
    miss = [r for r in rows if r["got"] != r["verdict"]]
    new = [r for r in rows if r["new"]]
    return {"cases": len(rows), "agree": len(rows) - len(miss),
            "milder": sum(-1 < STRICTNESS[r["got"]] < STRICTNESS[r["verdict"]] for r in miss),
            "cases_fixed_before_the_guide": len(new), "agree_on_those": sum(r["got"] == r["verdict"] for r in new),
            "disagreements": [{k: r[k] for k in ("id", "verdict", "got")} for r in miss]}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path)
    a = ap.parse_args(argv)
    cases = {c["id"]: c for c in read(HERE / "commission" / "cases.jsonl")}
    runs = {p.stem.removeprefix("answers-"): score(read(p), cases)
            for p in sorted((HERE / "commission").glob("answers-*.jsonl"))}
    for name, r in runs.items():
        extra = f"; {r['agree_on_those']}/{r['cases_fixed_before_the_guide']} on the cases fixed before the guide" \
            if r["cases_fixed_before_the_guide"] else ""
        print(f"{name:14} {r['agree']}/{r['cases']} agree with the Commission, {r['milder']} milder{extra}")
        for d in r["disagreements"]:
            print(f"    {d['id']}: {d['got']}, Commission {d['verdict']}")
    if a.out:
        a.out.write_text(json.dumps({"version": __version__, "runs": runs}, indent=2) + "\n", encoding="utf-8")
    g = runs.get(GATE["run"])
    return 0 if g and g["cases"] == len(cases) and g["agree"] >= GATE["agree"] and g["milder"] <= GATE["milder"] else 1


if __name__ == "__main__":
    sys.exit(main())
