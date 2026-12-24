import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from approvallab.core import approval_verdict
from approvallab import fixtures as f

def show(label, policy, owner, records, legal, launch):
    v = approval_verdict(policy, owner, records, legal, launch)
    print(f"{label}: verdict={v['verdict']} completeness={v['completeness']}")
    for flag in v["red_flags"]: print(f"  ! {flag}")
    for gap in v["gaps"]: print(f"  - gap: {gap}")
    return v

def main():
    print("AI launch approval and red-flag lab (fictional, offline; not legal advice)")
    show("Everything in place", f.FULL_POLICY, f.NAMED_OWNER, f.FULL_RECORDS, f.SIGNED_LEGAL, f.CLEAN_LAUNCH)
    show("Vendor trains on data", f.FULL_POLICY, f.NAMED_OWNER, f.FULL_RECORDS, f.SIGNED_LEGAL, f.VENDOR_TRAINS)
    show("No human override", f.FULL_POLICY, f.NAMED_OWNER, f.FULL_RECORDS, f.SIGNED_LEGAL, f.NO_OVERRIDE)
    show("No owner", f.FULL_POLICY, f.NO_OWNER, f.FULL_RECORDS, f.SIGNED_LEGAL, f.CLEAN_LAUNCH)
    show("No decision record", f.FULL_POLICY, f.NAMED_OWNER, f.NO_RECORDS, f.SIGNED_LEGAL, f.CLEAN_LAUNCH)
    show("Legal sign-off missing, no red flags", f.FULL_POLICY, f.NAMED_OWNER, f.FULL_RECORDS, f.UNSIGNED_LEGAL, f.CLEAN_LAUNCH)
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
