# AI Launch Approval and Red-Flag Lab

By Aventure Cloud

A fictional, offline, standard-library-only Python lab for the final launch
decision: is there an AI use policy, a named owner, complete records, and
legal sign-off — and is any red flag present that should pause the launch
no matter how good the paperwork looks?

**Not legal advice.** This is an approval-workflow simulation. What sign-off
a real launch needs depends on the use, the data, and the jurisdiction.

## The gate

Four sections are checked for completeness:

- **AI use policy** — exists, covers this use, data rules stated, approved
  tools listed, staff trained.
- **Named owner** — a named person, accountable role, named backup, and the
  authority to pause the launch.
- **Records completeness** — decision record kept, inputs logged,
  model/tool version logged, human decision logged, retention period set.
- **Legal sign-off** — signed, scope covers this use, conditions met,
  reviewer named.

Four **red flags** force a **PAUSE** verdict, overriding everything else:

1. the vendor trains on your data,
2. there is no human override,
3. there is no named owner,
4. there is no decision record.

With no red flags, remaining gaps give **CONDITIONAL** (fix the listed gaps
first); a complete record gives **APPROVE**. A red flag pauses even at 100%
paperwork completeness — that is the point of the lab.

## Run it

```bash
python3 scripts/demo.py
python3 scripts/eval_gate.py
~/.local/bin/uv run --with pytest python -m pytest -q
```

## Honest limits

- Offline simulation on fictional scenarios; no real companies, vendors,
  people, or launches.
- Boolean checklists verify that items are recorded, not that a policy is
  good, an owner is effective, or a sign-off was well judged.
- The four red flags are a deliberately short, high-signal list, not a
  complete risk register.

## Layout

- `approvallab/core.py` — policy/owner/records/legal checks, red flags,
  approval verdict
- `approvallab/fixtures.py` — fictional scenarios
- `scripts/demo.py`, `scripts/eval_gate.py`
- `tests/test_approvallab.py`
