"""Launch approval gate. Screening heuristics only -- not legal advice.

Approval needs four things on record: an AI use policy, a named owner,
complete decision records, and legal sign-off for this use. Four red flags
pause the launch outright, whatever else is in place:
  1. the vendor trains on your data,
  2. there is no human override,
  3. there is no named owner,
  4. there is no decision record.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Policy:
    exists: bool = False
    covers_this_use: bool = False
    data_rules_stated: bool = False
    approved_tools_listed: bool = False
    staff_trained: bool = False

@dataclass(frozen=True)
class Owner:
    named_owner: str = ""
    accountable_role: str = ""
    backup_named: bool = False
    can_pause_launch: bool = False

@dataclass(frozen=True)
class Records:
    decision_record_kept: bool = False
    inputs_logged: bool = False
    model_or_tool_version_logged: bool = False
    human_decision_logged: bool = False
    retention_period_set: bool = False

@dataclass(frozen=True)
class LegalSignoff:
    signed: bool = False
    scope_covers_this_use: bool = False
    conditions_met: bool = False
    reviewer_named: bool = False

@dataclass(frozen=True)
class Launch:
    vendor_trains_on_data: bool = False
    human_override_available: bool = True
    # owner and records are read from the Owner / Records objects

def _completeness(pairs) -> dict:
    missing = [label for ok, label in pairs if not ok]
    return {"complete": not missing, "missing": missing,
            "score": round((len(pairs) - len(missing)) / len(pairs), 4)}

def policy_check(policy: Policy) -> dict:
    return _completeness([
        (policy.exists, "AI use policy exists"),
        (policy.covers_this_use, "policy covers this use"),
        (policy.data_rules_stated, "policy states data rules"),
        (policy.approved_tools_listed, "approved tools are listed"),
        (policy.staff_trained, "staff are trained on the policy")])

def owner_check(owner: Owner) -> dict:
    return _completeness([
        (bool(owner.named_owner.strip()), "a named owner"),
        (bool(owner.accountable_role.strip()), "owner accountable role"),
        (owner.backup_named, "a named backup owner"),
        (owner.can_pause_launch, "owner can pause the launch")])

def records_check(records: Records) -> dict:
    return _completeness([
        (records.decision_record_kept, "decision record is kept"),
        (records.inputs_logged, "inputs are logged"),
        (records.model_or_tool_version_logged, "model/tool version is logged"),
        (records.human_decision_logged, "human decision is logged"),
        (records.retention_period_set, "retention period is set")])

def legal_check(legal: LegalSignoff) -> dict:
    return _completeness([
        (legal.signed, "legal sign-off is signed"),
        (legal.scope_covers_this_use, "sign-off scope covers this use"),
        (legal.conditions_met, "sign-off conditions are met"),
        (legal.reviewer_named, "legal reviewer is named")])

def red_flags(launch: Launch, owner: Owner, records: Records) -> list:
    flags = []
    if launch.vendor_trains_on_data:
        flags.append("RED FLAG: vendor trains on your data")
    if not launch.human_override_available:
        flags.append("RED FLAG: no human override")
    if not owner.named_owner.strip():
        flags.append("RED FLAG: no named owner")
    if not records.decision_record_kept:
        flags.append("RED FLAG: no decision record")
    return flags

def approval_verdict(policy: Policy, owner: Owner, records: Records,
                     legal: LegalSignoff, launch: Launch) -> dict:
    """APPROVE / CONDITIONAL / PAUSE. Any red flag means PAUSE."""
    sections = {"policy": policy_check(policy), "owner": owner_check(owner),
                "records": records_check(records), "legal": legal_check(legal)}
    flags = red_flags(launch, owner, records)
    gaps = [f"{name}: {item}" for name, s in sections.items() for item in s["missing"]]
    completeness = round(sum(s["score"] for s in sections.values()) / len(sections), 4)
    if flags:
        verdict = "PAUSE"
    elif gaps:
        verdict = "CONDITIONAL"
    else:
        verdict = "APPROVE"
    return {"verdict": verdict, "red_flags": flags, "gaps": gaps,
            "completeness": completeness, "sections": sections}
