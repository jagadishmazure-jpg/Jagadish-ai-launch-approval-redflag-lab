"""Fictional launch scenarios. No real companies, vendors, or people."""
from .core import Policy, Owner, Records, LegalSignoff, Launch

FULL_POLICY = Policy(True, True, True, True, True)
NO_POLICY = Policy()
NAMED_OWNER = Owner(named_owner="A. Example", accountable_role="Product lead",
                    backup_named=True, can_pause_launch=True)
NO_OWNER = Owner()
FULL_RECORDS = Records(True, True, True, True, True)
NO_RECORDS = Records()
SIGNED_LEGAL = LegalSignoff(True, True, True, True)
UNSIGNED_LEGAL = LegalSignoff()
CLEAN_LAUNCH = Launch(vendor_trains_on_data=False, human_override_available=True)
VENDOR_TRAINS = Launch(vendor_trains_on_data=True, human_override_available=True)
NO_OVERRIDE = Launch(vendor_trains_on_data=False, human_override_available=False)
