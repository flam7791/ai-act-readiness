"""Render the readiness pack: Markdown for the executive committee, JSON for other tools."""
from __future__ import annotations

import json
from collections import Counter
from datetime import date

from .classify import HIGH_RISK, INSUFFICIENT, PROHIBITED
from .readiness import AMBER, CATEGORY_ORDER, GREEN, RED, Portfolio

DOT = {RED: "RED", AMBER: "AMBER", GREEN: "GREEN"}


def _n(k: int, word: str) -> str:
    return f"{k} {word}" + ("" if k == 1 else "s")


def _months(days: int) -> str:
    return f"{days / 30.44:.0f} months" if days >= 0 else f"{-days} days overdue"


def _ids(ucs: list) -> str:
    return ", ".join(u.uc["id"] for u in ucs)


def _long(d: date) -> str:
    return f"{d.day} {d:%B %Y}"


def _stop(p: Portfolio, prohibited: list) -> list[str]:
    """One decision per application date, because two of the prohibitions started later."""
    out = []
    for due in sorted({o.due for u in prohibited for o in u.obligations}):
        names = ", ".join(f"{u.uc['id']} ({u.uc['name']})" for u in prohibited if any(o.due == due for o in u.obligations))
        out.append(f"**Stop or redesign** {names}: the screening matches a prohibited practice, "
                   f"applicable {'since' if due <= p.as_of else 'from'} {_long(due)}.")
    return out


def _close_overdue(ucs: list) -> list[str]:
    late = [(u.uc["id"], [f"{o.id} ({o.ref})" for o in u.obligations if o.overdue])
            for u in ucs if u.classification.category != PROHIBITED]
    text = "; ".join(f"{uid} {', '.join(items)}" for uid, items in late if items)
    return [f"**Close overdue obligations now:** {text}."] if text else []


def _fund(p: Portfolio, high_risk: list) -> list[str]:
    obligations = [o for u in high_risk for o in u.obligations]
    if not high_risk:
        return []
    open_, due = sum(o.evidence != "done" for o in obligations), min(o.due for o in obligations)
    return [f"**Fund the high-risk programme:** {_n(len(high_risk), 'system')}, {open_} of {len(obligations)} obligations open, "
            f"first due {_long(due)} ({_months((due - p.as_of).days)} left)."]


def _train(p: Portfolio) -> list[str]:
    low = [r for r in p.literacy if r.coverage < p.literacy_target]
    if not low:
        return []
    operators = [r for r in low if r.operates_high_risk]
    groups = ", ".join(f"{r.role_group} {r.coverage:.0%}" for r in (operators or low))
    return [f"**AI literacy:** {_n(len(low), 'role group')} below the {p.literacy_target:.0%} internal target"
            + (f", including staff who operate high-risk systems ({groups})." if operators else f" ({groups}).")]


def decisions(p: Portfolio) -> list[str]:
    def having(category: str) -> list:
        return [u for u in p.use_cases if u.classification.category == category]

    review = [u for u in p.use_cases if u.classification.legal_review]
    incomplete = having(INSUFFICIENT)
    out = _stop(p, having(PROHIBITED)) + _close_overdue(p.use_cases)
    if review:
        out.append(f"**Ask counsel to confirm the Art. 6(3) derogation** for {_ids(review)}; plan as high-risk until it is confirmed.")
    out += _fund(p, having(HIGH_RISK))
    if incomplete:
        out.append(f"**Complete the screening** for {_ids(incomplete)} before it progresses: no category is proposed on missing answers.")
    return out + _train(p)


def _glance(p: Portfolio) -> list[str]:
    cats = Counter(u.classification.category for u in p.use_cases)
    rags = Counter(u.rag for u in p.use_cases)
    out = ["", "## Portfolio at a glance", "",
           f"{len(p.use_cases)} use cases: " + ", ".join(f"{cats[c]} {c}" for c in CATEGORY_ORDER if cats[c]) + ". "
           f"Status: {rags[RED]} red, {rags[AMBER]} amber, {rags[GREEN]} green.", "",
           "| Use case | Unit | Role | Proposed category | Status | Open obligations | Next due |", "|---|---|---|---|---|---|---|"]
    for u in sorted(p.use_cases, key=lambda u: ([RED, AMBER, GREEN].index(u.rag), u.uc["id"])):
        due = [o.due for o in u.obligations if o.evidence != "done"]
        out.append(f"| {u.uc['id']} {u.uc['name']} | {u.uc.get('business_unit', '')} | "
                   f"{u.uc.get('role', '?').replace('_', ' ')} | {u.classification.category} | {DOT[u.rag]} | "
                   f"{len(due)} of {len(u.obligations)} | {min(due).isoformat() if due else '-'} |")
    return out


def _literacy(p: Portfolio) -> list[str]:
    out = ["", "## AI literacy (Art. 4)", "", p.rules["literacy"]["note"], "",
           "| Role group | In scope | Completed | Coverage | Operates high-risk AI | Measures |", "|---|---|---|---|---|---|"]
    for r in p.literacy:
        flag = " (below target)" if r.coverage < p.literacy_target else ""
        out.append(f"| {r.role_group} | {r.in_scope} | {r.completed} | {r.coverage:.0%}{flag} | "
                   f"{'yes' if r.operates_high_risk else 'no'} | {r.measures} |")
    in_scope, done = sum(r.in_scope for r in p.literacy), sum(r.completed for r in p.literacy)
    return out + ([f"| **All** | {in_scope} | {done} | {done / in_scope:.0%} | | |"] if in_scope else [])


def _obligation_row(o) -> str:
    evidence = o.evidence + (f" ({o.evidence_ref})" if o.evidence_ref else "")
    left = "-" if o.evidence == "done" else f"{o.days_left} (overdue)" if o.overdue else o.days_left
    return f"| {o.id} {o.title} | {o.ref} | {o.due.isoformat()} | {evidence} | {left} |"


def _detail(u) -> list[str]:
    c = u.classification
    out = [f"### {u.uc['id']} {u.uc['name']}: {c.category} ({DOT[u.rag]})", "", u.uc.get("purpose", ""), "",
           *(f"- {r}" for r in c.reasons)]
    if u.actions:
        out += ["", "**Next:** " + " ".join(u.actions)]
    if u.obligations:
        out += ["", "| Obligation | Article | Due | Evidence | Days left |", "|---|---|---|---|---|",
                *map(_obligation_row, u.obligations)]
    return [*out, ""]


def markdown(p: Portfolio, organisation: str) -> str:
    return "\n".join([
        f"# AI Act readiness: {organisation}", "",
        f"As of {p.as_of.isoformat()}. Rules: {p.rules['basis']}; dates checked {p.rules['checked']}.", "",
        "> Classification proposals for legal review, not legal advice. Every line below shows the screening "
        "answers and articles it rests on, so it can be challenged.", "",
        "## Decisions for the executive committee", "",
        *([f"{i}. {d}" for i, d in enumerate(decisions(p), 1)] or ["No decision needed this cycle."]),
        *_glance(p), *_literacy(p), "", "## Use case detail", "",
        *(line for u in sorted(p.use_cases, key=lambda u: u.uc["id"]) for line in _detail(u)),
        "## Data quality", "", *([f"- {x}" for x in p.data_issues] or ["No issues found in the input files."]),
        "", "## Basis", "", p.rules["note"], ""])


def as_json(p: Portfolio, organisation: str) -> str:
    return json.dumps({
        "organisation": organisation, "as_of": p.as_of.isoformat(), "basis": p.rules["basis"],
        "decisions": decisions(p),
        "use_cases": [{
            "id": u.uc["id"], "name": u.uc["name"], "category": u.classification.category, "status": u.rag,
            "legal_review": u.classification.legal_review, "reasons": u.classification.reasons,
            "missing": u.classification.missing, "actions": u.actions,
            "obligations": [{"id": o.id, "ref": o.ref, "due": o.due.isoformat(), "evidence": o.evidence,
                             "days_left": o.days_left, "overdue": o.overdue} for o in u.obligations],
        } for u in p.use_cases],
        "literacy": [{"role_group": r.role_group, "in_scope": r.in_scope, "completed": r.completed,
                      "coverage": round(r.coverage, 3), "operates_high_risk": r.operates_high_risk}
                     for r in p.literacy],
        "data_issues": p.data_issues,
    }, indent=2, ensure_ascii=False)
