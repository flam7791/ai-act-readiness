"""What the page about this tool lets a visitor change, and how the answer is worked out."""
from __future__ import annotations

import json
from pathlib import Path

from ai_act_readiness.classify import DEROGATION, HIGH_RISK, INSUFFICIENT, MINIMAL, PROHIBITED, TRANSPARENCY, classify, load_rules

REPO = "ai-act-readiness"
FILES = ["src", "examples/northwind"]
ABOUT = "Answer nine questions about an AI use and see its proposed EU AI Act category, the reasons and the duties that follow."
CONTROLS_TITLE = "Describe an AI use"
CASES = json.loads((Path(__file__).resolve().parents[1] / "examples/northwind/portfolio.json").read_text(encoding="utf-8"))["use_cases"]
NONE = "none"
ANSWERS = ("role", "prohibited_practice", "emotion_recognition", "annex_iii_area", "derogation_ground", "profiling",
           "interacts_with_people", "generates_synthetic_content", "deepfake_published")
TONE = {PROHIBITED: "bad", HIGH_RISK: "warn", DEROGATION: "warn", INSUFFICIENT: "warn", TRANSPARENCY: "", MINIMAL: "good"}
MEANING = {
    PROHIBITED: "The Act bans it. Stop the use, or redesign it so the banned part is gone.",
    HIGH_RISK: "Allowed, with the heaviest duties.",
    DEROGATION: "In a listed area, but the owner claims it only does a side task. Counsel has to confirm that.",
    TRANSPARENCY: "Allowed. People must be told they are dealing with AI, or with something AI made.",
    MINIMAL: "Allowed, with no specific duty from these answers.",
}


def _answers(uc: dict) -> dict:
    return {a: NONE if uc.get(a) is None else uc[a] for a in ANSWERS}


def _options(pairs: list[tuple[str, str]]) -> list[dict]:
    return [{"value": value, "text": text} for value, text in pairs]


PRESETS = {"example": {uc["id"]: _answers(uc) for uc in CASES}}
STATE = {"example": "UC03", **PRESETS["example"]["UC03"]}
CONTROLS = [
    {"name": "example", "type": "select", "label": "Start from", "hint": "Then change any answer below.",
     "options": _options([(uc["id"], uc["name"]) for uc in CASES])},
    {"name": "role", "type": "select", "label": "Who built it?",
     "options": _options([("deployer", "We bought it"), ("provider", "We built it for others"), ("provider_and_deployer", "We built it and use it")])},
    {"name": "prohibited_practice", "type": "select", "label": "Does it do any of these?",
     "options": _options([
         (NONE, "None of these"), ("exploiting_vulnerabilities", "Targets people because they are old, ill or short of money"),
         ("manipulative_techniques", "Pushes people with hidden or deceptive techniques"),
         ("social_scoring", "Treats people worse using unrelated behaviour data"),
         ("crime_prediction_by_profiling", "Predicts crime from a profile alone"),
         ("untargeted_facial_scraping", "Collects faces in bulk from the web or cameras"),
         ("biometric_categorisation_sensitive", "Infers race, religion, politics or orientation from the body")])},
    {"name": "emotion_recognition", "type": "select", "label": "Does it read emotions from face, voice or body?",
     "hint": "Written text and tiredness do not count.",
     "options": _options([(NONE, "No"), ("workplace", "Yes, of staff or applicants"), ("education", "Yes, of pupils or students"),
                          ("other", "Yes, of customers or others")])},
    {"name": "annex_iii_area", "type": "select", "label": "What is it used for?",
     "options": _options([
         (NONE, "None of the areas below"), ("4a_recruitment_selection", "Finding, filtering or ranking applicants"),
         ("4b_work_decisions_monitoring", "Pay, promotion, tasks or monitoring at work"),
         ("5b_creditworthiness", "Judging whether a person can repay"),
         ("5c_life_health_insurance_pricing", "Risk or price of life or health insurance"),
         ("5a_public_benefits", "Deciding on public benefits"), ("3_education", "Admission, marks or exams"),
         ("1_biometrics", "Recognising people at a distance"), ("2_critical_infrastructure", "Safety of energy, water, traffic or networks"),
         ("5d_emergency_dispatch", "Sorting emergency calls")])},
    {"name": "derogation_ground", "type": "select", "label": "Does it only do a side task there?",
     "only": {"name": "annex_iii_area", "values": ["4a_recruitment_selection", "4b_work_decisions_monitoring", "5b_creditworthiness",
                                                  "5c_life_health_insurance_pricing", "5a_public_benefits", "3_education", "1_biometrics",
                                                  "2_critical_infrastructure", "5d_emergency_dispatch"]},
     "options": _options([
         (NONE, "No, or not sure"), ("narrow_procedural_task", "One mechanical step, such as scheduling"),
         ("improves_completed_human_activity", "Polishes work a person has finished"),
         ("detects_patterns_without_replacing_review", "Looks back at past decisions for patterns"),
         ("preparatory_task", "Gathers material and evaluates nobody")])},
    {"name": "profiling", "type": "toggle", "label": "It judges or predicts something about a person"},
    {"name": "interacts_with_people", "type": "toggle", "label": "People talk or write to it"},
    {"name": "generates_synthetic_content", "type": "toggle", "label": "It writes text or makes images, sound or video"},
    {"name": "deepfake_published", "type": "toggle", "label": "It publishes realistic fakes"},
]


def _classified(answers: dict):
    uc = {k: None if v == NONE and k not in ("emotion_recognition", "role") else v for k, v in answers.items()}
    if uc.get("derogation_ground") is None or uc["annex_iii_area"] is None:
        uc.pop("derogation_ground", None)
    return classify({"id": "this use", **uc}, load_rules())


def view(state: dict) -> dict:
    answers = {a: state[a] for a in ANSWERS}
    result = _classified(answers)
    name = next(uc["name"] for uc in CASES if uc["id"] == state["example"])
    changed = answers != PRESETS["example"][state["example"]]
    subject = f"Your version of {name[0].lower() + name[1:] if name[1].islower() else name}" if changed else name
    blocks: list[dict] = [
        {"type": "verdict", "tone": TONE[result.category], "title": f"Proposed: {result.category}", "text": MEANING.get(result.category, "")},
        {"type": "list", "title": "Why", "items": result.reasons}]
    if result.obligations:
        blocks.append({"type": "table", "title": f"What follows ({len(result.obligations)})",
                       "columns": [{"text": "Duty"}, {"text": "Article"}, {"text": "Due", "num": True}],
                       "rows": [{"cells": [o.title, o.ref, o.due.isoformat()]} for o in result.obligations]})
    rows = []
    for uc in CASES:
        c = _classified(_answers(uc)).category
        rows.append({"picked": uc["id"] == state["example"],
                     "cells": [{"text": uc["name"], "set": {"example": uc["id"]}, "sub": uc["purpose"]}, {"text": c, "tone": TONE[c]}]})
    blocks.append({"type": "table", "title": "Northwind's eight uses", "columns": [{"text": "Use"}, {"text": "Proposed category"}], "rows": rows})
    verb = {PROHIBITED: "looks prohibited.", HIGH_RISK: "is allowed, as a high-risk use.", MINIMAL: "is allowed.",
            TRANSPARENCY: "is allowed, if people are told it is AI.", DEROGATION: "may be exempt; counsel has to confirm."}
    return {"answer": f"{subject} {verb.get(result.category, 'cannot be placed yet.')} "
                      "This is a proposal for counsel, with the reasons and articles behind it.", "blocks": blocks}
