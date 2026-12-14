DECISION: ESCALATE

**Why**

The build meets R1–R14 by the reviewers' account, round 2 is all `VERDICT: PASS`, and every change kept from round 1 is fixed. I escalate only for the two open defaults, which are yours to decide: D2 is about what the guard refuses, including a step this repo's own unattended builds need, and D1 raises a cost limit.

**Open items**

- None: no CHANGE is unresolved. The code, test, behaviour and docs reviewers' round 1 changes are all fixed in round 2.
- Minor nits remain in `findings.md`, none blocking:
  - The end-to-end test uses `sys.executable`, not the hook's `uv run` command (test).
  - `docs/REFERENCE.md:566` promises slightly more than the guard does (docs).
  - `README.md:211` doesn't mention the new hook (docs).

**Decisions to confirm**

- ESCALATED: D1: it raises two test-selection limits, which bound what a round's tests cost, so it is yours to set. The builder's case for yes is sound: `test_guard.py` really does reach `cmd_ready` and `folder_ignores`, `tests/test_round_tests.py` records why, 355 raised `_resolve_trunk`'s limit the same way, and the added time it gives is 0.7s.
- ESCALATED: D2: it decides what the approved R2 refuses.
  - `guarded()` includes `record`, which `/sdlc:setup` grants, and `AGENTS.md` tells whoever edits `guide/` or `defaults/` to run it.
  - A factory builder has no typed skill, so once this is loaded that step would be refused and the gate's drift test would fail.
  - Related, from the round 2 behaviour review: headless sessions started with plain words, which ran `sdlc.py new` or `retro`, would be refused too. The reviewer didn't check what had started them.

**For the person at ship**

- **The new hook:** look first at `hooks/hooks.json` and at `scripts/guard.py`, `active_skill()` and `decide()`. You approved this second, deciding `PreToolUse` hook in the spec (*Contracts touched*, "The plugin's only hook … THIS CHANGES"; R1).
- **The guide sentence:** `guide/process.md`, *Confirm before write*, now says a user-only skill's steps are never run by hand. You approved it in the spec (R13).
- **Live checks:** run Verification 1–6 before landing, check 2 especially. Round 1's guard refused every really typed skill while all its tests passed. Round 2 adds the recorded shape, and its behaviour review recognised all 30 typed commands it replayed.
- **If check 5 fails:** the `!` note in `docs/REFERENCE.md` has to change.
- **Wider than it looks:** as R7 words it, a command that only mentions a step, such as `grep "sdlc.py ship" docs`, is also refused outside that skill.
- **Gate:** the recorded round 2 gate ran at round scope (`./round-check.sh`), not the full suite.

- IMPACT: minor — hosts gain a guard that refuses a skill's write steps unless the person started that skill; skills, the factory and your own `!` commands are meant to run as before.

**Undone items**

- UNDONE: `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` (`host0`, `host2`) fails when run from a session that sets `BASH_DEFAULT_TIMEOUT_MS`/`BASH_MAX_TIMEOUT_MS` (a factory builder's session does): the test never clears the inherited values. It passes with them unset. Not this change's; a `monkeypatch.delenv` for both, before the case's own, fixes it. → dropped: the same fault as the `pre-existing:` item for tests/test_machine.py:2402, which is filed as a nit
- UNDONE: Spec Verification 6 (the delay one `uv run` of `guard.py` adds to a plain `ls`) is the person's live check; write its figure here when it's measured. → dropped: it is one of your live checks at the landing, not follow-up work
- UNDONE: pre-existing: scripts/metrics.py:292: `COMMAND_RE` only matches an entry that starts with `<command-name>`. A non-`sdlc` command written `<command-message>` first is therefore not counted as a command, and its tags may be counted as the person's words. → nit: scripts/metrics.py: COMMAND_RE misses a typed command recorded with command-message first {metrics S med}
- UNDONE: pre-existing: tests/test_machine.py:2402: `test_a_sessions_bash_timeouts_make_room_for_the_wait` doesn't clear inherited `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS`, so it fails in a builder session (from `notes.md`; I didn't rerun it). → nit: tests/test_machine.py: Clear inherited Bash timeout variables in the sessions timeout test {tests S med}
