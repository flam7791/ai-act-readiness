"""Classify one AI use case under the AI Act and list the obligations that follow.

The output is a *classification proposal for legal review*: every result carries the articles
and the screening answers it rests on, so a lawyer can check the reasoning rather than trust it.
A missing screening answer gives INSUFFICIENT, never a silent "minimal risk".
"""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import date
from importlib import resources

PROHIBITED = "prohibited"
HIGH_RISK = "high-risk"
DEROGATION = "not high-risk (Art. 6(3) claimed, legal review)"
TRANSPARENCY = "transparency obligations"
MINIMAL = "minimal risk"
INSUFFICIENT = "insufficient information"

ROLES = {"provider", "deployer", "provider_and_deployer"}
EMOTION = {"none", "workplace", "education", "other"}
YES_NO = ["profiling", "interacts_with_people", "generates_synthetic_content", "deepfake_published"]
SCREENING_FIELDS = [
    "role", "prohibited_practice", "annex_iii_area", "profiling",
    "interacts_with_people", "generates_synthetic_content", "deepfake_published",
    "emotion_recognition",
]


def load_rules() -> dict:
    return json.loads(resources.files("ai_act_readiness").joinpath("rules.json").read_text(encoding="utf-8"))


@dataclass
class Obligation:
    id: str
    title: str
    ref: str
    due: date


@dataclass
class Classification:
    use_case_id: str
    category: str
    reasons: list[str] = field(default_factory=list)
    obligations: list[Obligation] = field(default_factory=list)
    missing: list[str] = field(default_factory=list)
    legal_review: bool = False


def _unanswered(uc: dict) -> list[str]:
    """Questions with no usable answer. A blank or a word where a yes or no belongs is not a "no".

    prohibited_practice and annex_iii_area may be null: null there is the answer "none".
    """
    out = [f for f in SCREENING_FIELDS if f not in uc]
    if "role" in uc and uc["role"] not in ROLES:
        out.append("role (must be provider, deployer or provider_and_deployer)")
    out += [f"{f} (must be true or false)" for f in YES_NO if f in uc and not isinstance(uc[f], bool)]
    if "emotion_recognition" in uc and uc["emotion_recognition"] not in EMOTION:
        out.append("emotion_recognition (must be none, workplace, education or other)")
    # Optional question, but a blank or unclear answer to it is still not a "no".
    if "public_service_deployer" in uc and not isinstance(uc["public_service_deployer"], bool):
        out.append("public_service_deployer (must be true or false)")
    return out


def _role_matches(ob_role: str, uc_role: str) -> bool:
    if ob_role == "any":
        return True
    return uc_role == ob_role or uc_role == "provider_and_deployer"


@dataclass
class _Proposal:
    """A category in the making: the tags decide which obligations follow."""
    category: str
    reasons: list[str] = field(default_factory=list)
    tags: set[str] = field(default_factory=set)
    legal_review: bool = False
    missing: list[str] = field(default_factory=list)


def _unknown(question: str, label: str, code: str) -> _Proposal:
    return _Proposal(INSUFFICIENT, [f"Unknown {label} '{code}'."], missing=[question])


def _prohibited(practice: str, rules: dict) -> _Proposal:
    ref = rules["prohibited_practices"].get(practice)
    if ref is None:
        return _unknown("prohibited_practice", "prohibited-practice code", practice)
    return _Proposal(PROHIBITED, [f"Screening answer '{practice}' matches a prohibited practice ({ref})."], {"prohibited"})


def _fria(area: str, uc: dict, rules: dict) -> tuple[bool, str]:
    """Whether a deployer owes a fundamental rights impact assessment, and why. Empty when there is nothing to say."""
    if uc["role"] == "provider" or area == "2_critical_infrastructure":
        return False, ""
    if area in rules["fria_areas"]:
        return True, "As a deployer under point 5(a), 5(b) or 5(c), it needs a fundamental rights impact assessment before use (Art. 27)."
    if uc.get("public_service_deployer"):
        return True, ("As a public body or a private provider of public services, the deployer needs a fundamental rights impact "
                      "assessment before use (Art. 27).")
    if "public_service_deployer" not in uc:
        return False, ("If the deployer is a public body or provides public services, a fundamental rights impact assessment is also "
                       "needed (Art. 27); the screening does not say.")
    return False, ""


def _annex_iii(area: str, uc: dict, rules: dict) -> _Proposal:
    ref = rules["annex_iii_areas"].get(area)
    if ref is None:
        return _unknown("annex_iii_area", "Annex III area", area)
    ground = uc.get("derogation_ground")
    if ground and not uc["profiling"]:
        ground_ref = rules["derogation_grounds"].get(ground)
        if ground_ref is None:
            return _unknown("derogation_ground", "derogation ground", ground)
        return _Proposal(DEROGATION, [f"Use falls under {ref}; the owner claims {ground_ref} ('{ground}') and no profiling. "
                                      "Legal review must confirm the derogation before the system is treated as not high-risk."],
                         {"derogation"}, legal_review=True)
    reason = f"Use falls under {ref}."
    if ground:
        reason += (f" The Art. 6(3) derogation claimed ('{ground}') cannot apply "
                   "because the system profiles natural persons (Art. 6(3), last subparagraph).")
    p = _Proposal(HIGH_RISK, [reason], {"high_risk"})
    owed, why = _fria(area, uc, rules)
    if owed:
        p.tags.add("high_risk_fria")
    if why:
        p.reasons.append(why)
    if area.startswith("4"):
        p.tags.add("high_risk_workplace")
    return p


def _no_listed_use(uc: dict) -> _Proposal:
    p = _Proposal(MINIMAL, ["No prohibited practice and no Annex III use in the screening answers."])
    if uc["profiling"]:
        p.reasons.append("The system profiles people, but outside an Annex III use profiling alone does not make it "
                         "high-risk under the AI Act (data-protection rules still apply).")
    return p


def _emotion_at_work_or_school(emotion: str, rules: dict) -> _Proposal:
    place = "at the workplace" if emotion == "workplace" else "in education institutions"
    ref = rules["prohibited_practices"]["emotion_recognition_workplace_or_education"]
    return _Proposal(PROHIBITED, [f"Emotion recognition {place} is prohibited ({ref}), "
                                  "unless for medical or safety reasons, which the screening does not record."], {"prohibited"})


def _add_transparency(p: _Proposal, uc: dict) -> None:
    """Article 50 duties come on top of any category that is not prohibited."""
    flags = {"interacts_with_people": "interacts directly with people", "generates_synthetic_content": "generates synthetic content",
             "deepfake_published": "publishes deep fakes or AI-generated text"}
    raised = [flag for flag in flags if uc[flag]]
    p.tags.update(raised)
    p.reasons += [f"The system {flags[flag]}." for flag in raised]
    if uc["generates_synthetic_content"] and uc["role"] == "deployer":
        p.reasons.append("Machine-readable marking (Art. 50(2)) is the provider's duty; as a deployer, "
                         "check that the vendor provides it.")
    if uc["emotion_recognition"] == "other":
        p.tags.add("emotion_recognition_permitted")
        p.reasons.append("The system recognises emotions outside the workplace and education, so people exposed to it must be told.")
    if p.category == MINIMAL and raised:
        p.category = TRANSPARENCY


def _obligations(uc: dict, tags: set[str], rules: dict) -> list[Obligation]:
    in_service, out = uc.get("in_service_since"), []
    for ob in rules["obligations"]:
        if ob["applies_to"] not in tags or not _role_matches(ob["role"], uc["role"]):
            continue
        due, ref = ob["due"], ob["ref"]
        if ob["id"] == "PROHIB":
            due = rules["prohibited_practice_dates"].get(uc["prohibited_practice"], due)
        alt = ob.get("due_if_in_service_before")
        if alt and in_service and in_service < alt["date"]:
            due, ref = alt["due"], f"{ref}; {alt['ref']}"
        out.append(Obligation(ob["id"], ob["title"], ref, date.fromisoformat(due)))
    return out


def _propose(uc: dict, rules: dict) -> _Proposal:
    practice, area, emotion = uc["prohibited_practice"], uc["annex_iii_area"], uc["emotion_recognition"]
    if emotion == "other" and not area:
        # Emotion recognition that is not prohibited is itself an Annex III use, point 1(c).
        area = "1c_emotion_recognition"
    p = _prohibited(practice, rules) if practice else _annex_iii(area, uc, rules) if area else _no_listed_use(uc)
    if p.category in (PROHIBITED, INSUFFICIENT):
        return p
    if emotion in ("workplace", "education"):
        return _emotion_at_work_or_school(emotion, rules)
    _add_transparency(p, uc)
    return p


def classify(uc: dict, rules: dict | None = None) -> Classification:
    rules = rules or load_rules()
    uid, missing = uc.get("id", "?"), _unanswered(uc)
    if missing:
        return Classification(uid, INSUFFICIENT, [f"Screening incomplete: {', '.join(missing)}. "
                                                  "No category is proposed until every question is answered."],
                              missing=missing)
    p = _propose(uc, rules)
    return Classification(uid, p.category, p.reasons, _obligations(uc, p.tags, rules), p.missing, p.legal_review)
