import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from approvallab.core import approval_verdict, red_flags
from approvallab import fixtures as f
checks = []
def check(name, ok, detail=""):
    checks.append(ok); print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")

clean = approval_verdict(f.FULL_POLICY, f.NAMED_OWNER, f.FULL_RECORDS, f.SIGNED_LEGAL, f.CLEAN_LAUNCH)
check("clean-launch-approves", clean["verdict"] == "APPROVE" and clean["completeness"] == 1.0, clean["verdict"])
for name, args in [
    ("vendor-trains-pauses", (f.FULL_POLICY, f.NAMED_OWNER, f.FULL_RECORDS, f.SIGNED_LEGAL, f.VENDOR_TRAINS)),
    ("no-override-pauses", (f.FULL_POLICY, f.NAMED_OWNER, f.FULL_RECORDS, f.SIGNED_LEGAL, f.NO_OVERRIDE)),
    ("no-owner-pauses", (f.FULL_POLICY, f.NO_OWNER, f.FULL_RECORDS, f.SIGNED_LEGAL, f.CLEAN_LAUNCH)),
    ("no-decision-record-pauses", (f.FULL_POLICY, f.NAMED_OWNER, f.NO_RECORDS, f.SIGNED_LEGAL, f.CLEAN_LAUNCH)),
]:
    v = approval_verdict(*args)
    check(name, v["verdict"] == "PAUSE" and len(v["red_flags"]) >= 1, v["red_flags"])
cond = approval_verdict(f.FULL_POLICY, f.NAMED_OWNER, f.FULL_RECORDS, f.UNSIGNED_LEGAL, f.CLEAN_LAUNCH)
check("missing-legal-without-red-flag-is-conditional", cond["verdict"] == "CONDITIONAL", cond["verdict"])
check("red-flag-overrides-perfect-paperwork",
      approval_verdict(f.FULL_POLICY, f.NAMED_OWNER, f.FULL_RECORDS, f.SIGNED_LEGAL, f.VENDOR_TRAINS)["verdict"] == "PAUSE")
print(f"evaluation gate: {'PASSED' if all(checks) else 'FAILED'} ({sum(checks)}/{len(checks)} checks)")
raise SystemExit(0 if all(checks) else 1)
