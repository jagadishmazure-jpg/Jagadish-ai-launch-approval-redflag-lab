from approvallab.core import *
from approvallab import fixtures as f

def verdict(policy=f.FULL_POLICY, owner=f.NAMED_OWNER, records=f.FULL_RECORDS,
            legal=f.SIGNED_LEGAL, launch=f.CLEAN_LAUNCH):
    return approval_verdict(policy, owner, records, legal, launch)

def test_clean_launch_approves():
    v = verdict(); assert v["verdict"] == "APPROVE" and v["red_flags"] == [] and v["gaps"] == []
def test_completeness_full_is_one(): assert verdict()["completeness"] == 1.0
def test_vendor_trains_pauses():
    v = verdict(launch=f.VENDOR_TRAINS)
    assert v["verdict"] == "PAUSE" and any("trains on your data" in x for x in v["red_flags"])
def test_no_human_override_pauses():
    v = verdict(launch=f.NO_OVERRIDE)
    assert v["verdict"] == "PAUSE" and any("no human override" in x for x in v["red_flags"])
def test_no_owner_pauses():
    v = verdict(owner=f.NO_OWNER)
    assert v["verdict"] == "PAUSE" and any("no named owner" in x for x in v["red_flags"])
def test_blank_owner_name_pauses():
    assert verdict(owner=Owner(named_owner="   "))["verdict"] == "PAUSE"
def test_no_decision_record_pauses():
    v = verdict(records=f.NO_RECORDS)
    assert v["verdict"] == "PAUSE" and any("no decision record" in x for x in v["red_flags"])
def test_record_kept_but_partial_is_conditional():
    v = verdict(records=Records(decision_record_kept=True))
    assert v["verdict"] == "CONDITIONAL" and v["red_flags"] == []
def test_missing_policy_conditional_not_pause():
    v = verdict(policy=f.NO_POLICY)
    assert v["verdict"] == "CONDITIONAL" and any(g.startswith("policy:") for g in v["gaps"])
def test_missing_legal_conditional():
    v = verdict(legal=f.UNSIGNED_LEGAL)
    assert v["verdict"] == "CONDITIONAL" and any(g.startswith("legal:") for g in v["gaps"])
def test_legal_scope_gap_named():
    v = verdict(legal=LegalSignoff(signed=True, scope_covers_this_use=False, conditions_met=True, reviewer_named=True))
    assert any("scope covers this use" in g for g in v["gaps"])
def test_red_flag_overrides_perfect_paperwork():
    assert verdict(launch=f.VENDOR_TRAINS)["completeness"] == 1.0
    assert verdict(launch=f.VENDOR_TRAINS)["verdict"] == "PAUSE"
def test_multiple_red_flags_all_listed():
    v = verdict(owner=f.NO_OWNER, records=f.NO_RECORDS, launch=Launch(True, False))
    assert v["verdict"] == "PAUSE" and len(v["red_flags"]) == 4
def test_policy_check_counts_missing():
    r = policy_check(f.NO_POLICY); assert not r["complete"] and len(r["missing"]) == 5 and r["score"] == 0.0
def test_owner_check_complete(): assert owner_check(f.NAMED_OWNER)["complete"]
def test_records_check_complete(): assert records_check(f.FULL_RECORDS)["complete"]
def test_legal_check_complete(): assert legal_check(f.SIGNED_LEGAL)["complete"]
def test_owner_without_pause_power_is_gap():
    owner = Owner(named_owner="A. Example", accountable_role="Lead", backup_named=True, can_pause_launch=False)
    v = verdict(owner=owner)
    assert v["verdict"] == "CONDITIONAL" and any("pause the launch" in g for g in v["gaps"])
def test_red_flags_helper_clean():
    assert red_flags(f.CLEAN_LAUNCH, f.NAMED_OWNER, f.FULL_RECORDS) == []
def test_sections_reported():
    v = verdict(); assert set(v["sections"]) == {"policy", "owner", "records", "legal"}
def test_fixing_red_flag_unpauses():
    assert verdict(launch=f.VENDOR_TRAINS)["verdict"] == "PAUSE"
    assert verdict(launch=f.CLEAN_LAUNCH)["verdict"] == "APPROVE"
