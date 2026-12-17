DECISION: READY

**Why**
- Both fixes are in. `_record_write()` refuses a symlinked record path, and `factory.py` now binds `SINCE_RE` and `FENCE_RE` once each.
- All three reviewers returned PASS in round 1. The builder ran the new test, which failed before the fix and passed after it. `build/round-1.gate.md` records a green `./check.sh`.
- The acceptance check in `checks.md` proves the "bound once" requirement. Only re-adding a binding could fail it, so it needs no suite test. It also confirms the strict `SINCE_RE` is the one left in force.
- No `spec.md` or `plan.md` exists (Tier 1). The build matches the intent's Approach, with one small addition the builder reported: `O_BINARY` where the platform has it. That keeps `newline="\n"` correct on Windows.

**Open items**
- None open. Two reviewers raised the same nit, and neither is a CHANGE. In `plugins/factory/scripts/factory.py` near line 2158, the comment above `APPROVES_RE` still says `factory_records.py` copies "the first and the last". `SINCE_RE` is no longer bound there, so the wording is stale. Raised by the code and docs reviewers. It is not in `notes.md`.

**Decisions to confirm**
- There is no `decisions.md`, so no blocking decision or default is open.

**For the person at ship**
- Look first at `_record_write()` in `plugins/factory/scripts/factory.py`. Check three things:
  - The `is_symlink()` check.
  - `O_NOFOLLOW` used only where `os` has it.
  - `newline="\n"` kept, with `O_BINARY` added.
- Then check that the first `SINCE_RE` and first `FENCE_RE` bindings are gone, and that the new test is `tests/test_machine.py::test_a_record_append_never_follows_a_symlink`.
- The change touches no published interface.

- IMPACT: patch — the factory's record appends refuse a symlink and a duplicate regex binding is gone. Nothing anyone holding the previous release must do differently, and nothing new they can do.

**Undone items**
- `notes.md` doesn't exist, so there are no unticked items.
