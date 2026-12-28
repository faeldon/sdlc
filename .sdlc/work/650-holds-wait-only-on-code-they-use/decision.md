DECISION: READY

**Why:** All nine requirements are built, and each has a test or `checks.md` check that fails without it. The reviewers' builder-run tests (code, test, docs, behaviour) all return `VERDICT: PASS`, and `build/round-1.gate.md` records a green gate. The change is additive: `HELD:` stays bare ids, so `status`, the board and `machine_pool.py` read what they read before. No decision is raised in the folder, and there is no `decisions.md`.

**Open items:** None. The three nits in `findings.md` are minor. All three were weighed low value, and none is a stop for a later run. F1 is `waits_on()` now running for a plain hold. F2 and F3 are one README line at `plugins/factory/README.md:83` that runs past the wrap width.

**Decisions to confirm:** None. There are no blocking decisions and no open defaults.

- SHOWN: The hold recommendation changed. Any overlap now offers `yes` first, even one in the same code. A hold chosen on overlaps alone waits only on the same-code changes when there are any. The question still names every overlap. — it changes what the person sees and is asked at every factory build that overlaps another change.
- SHOWN: The build skill is 31,680 bytes against its 31,700 ceiling. No ceiling was raised. — a later edit to that skill has only 20 bytes of room.
- SHOWN: `runs/held.md` gains a `KINDS:` line, and nothing acts on it yet. It is there for a later measure. — a record format change that is visible only in the file.
- PERSON: On the next `/sdlc-factory:build` that overlaps an open change in the same code, check that `yes (Recommended)` comes first and the same code is named. Then check that a hold leaves a `KINDS:` line in `runs/held.md`. The spec leaves this to the person's discretion, and no reviewer ran it live.

**For the person at ship:** Look first at `plugins/factory/scripts/holding.py`: `held_question()`, `_recommended()` and `cmd_hold()`. Then `scripts/run_records.py` for `held_kinds()`. After those, check the two prompt edits, `plugins/factory/agents/intent-writer.md` and `skills/intent/SKILL.md`. No published interface is touched beyond what the approved spec's *Contracts touched* names.

- IMPACT: patch — a hold's recommendation and scope get better, and the record gains one additive line. Nothing a holder of the previous release must change.

No `notes.md` was written, so there are no undone items. The builder's report says it has nothing in it.
