DECISION: READY

**Why:** All three reviewers returned PASS in round 1, and the round-1 gate record is `GATE: PASS`. Each Outcome item is built:
- `_split()` and `_still_open()` follow ANSI-C quoting for `$'…'` words.
- Recorded calls are split at `\n`, `\r\n` and `\r` only.
- `gate_jobs` is gone from the slot functions, their pinned copies, the `machine` dict and the callers. The retired-key warning entries stay, as the intent says.

The reviews found no open Critical, High or Medium finding. The change has no `spec.md` (Tier 1), `decisions.md` or `notes.md`, so there are no open defaults, blocking decisions or undone items.

**Open items:** none. These two minor nits are not blocking:
- code reviewer: `evidence.py:730` still uses `splitlines()` on a call's output. It only picks the last non-empty output line, so it does no harm.
- docs reviewer: `docs/REFERENCE.md:356` could drop the `gate_jobs` history.

**Decisions to confirm:** none.

- SHOWN: the behaviour reviewer didn't check that records written before this change read byte-for-byte the same, beyond the passing tests. The code reviewer says the new tests also check that both existing evidence fixtures read unchanged — worth knowing when you say yes.
- SHOWN: the intent's open question (split on `\n` alone, or escape the other break characters) is settled as splitting on `\n`, `\r\n` and `\r`. `\r` stays a break because a text-mode read turns a lone `\r` into `\n` anyway.

**For the person at ship:** look first at `plugins/factory/scripts/evidence.py`: the quote state in `_split()` and `_still_open()`, and `_lines()` where it replaced `splitlines()`. Then check that the signatures in `plugins/factory/scripts/factory.py` and `scripts/factory_records.py` match, and that `scripts/sdlc.py`'s `_machine_at()` and the hand gate agree with them. The evidence record format is touched only for records holding the named break characters, and no published interface changes.

- IMPACT: patch — an honest `## Evidence` citation no longer turns into a false "never ran" stop, and the `gate_jobs` parameter that was always 1 is removed. Nothing a host holds changes.
