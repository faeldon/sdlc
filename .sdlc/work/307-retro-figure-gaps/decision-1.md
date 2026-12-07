DECISION: ESCALATE

**Why:** All five reviewers passed round 2, the round 2 gate (`./check.sh`) is green, and both changes kept from round 1 were made. D1 is still open, and it is a question of scope: whether this change covers a hand-written spec that the factory then built. The intent says "a hand-written spec gets the same drift figure", and the build does not do that for this case, so only you can accept the narrower version.

**Open items**

No CHANGE is unresolved. These low-value nits remain, all marked `minor` in `findings.md`:
- code: `_autopilot_calls()` compares answers as exact text, so a reworded confirmation can count as `overturned`.
- code: `cmd_mark_spec()` repeats the checks in `cmd_upgrade()` and the frontmatter bounds code in `_stamp()`.
- security: `mark-spec` follows a symlinked `spec.md`.
- test: the "no frontmatter block" refusal in `mark-spec` has no test case.
- test: no test gives `hand_spec_counts()` a `spec_hash:` that isn't an object id.
- docs: "read from the change's branch alone" in `docs/REFERENCE.md` no longer covers a hand spec's drift.
- docs: the `drift` definition in `docs/REFERENCE.md` doesn't mention the `spec_hash:` blob.

**Decisions to confirm**

- ESCALATED: D1: This is a scope call. R8's parenthetical and the Design limit the fallback to `spec_counts()` returning None, and the build follows that. The intent's Outcome and R8's opening words ("no spec-writer draft") read more broadly, so a `/sdlc:spec` spec built by the factory records a `spec_hash:` that nothing reads. You can accept that gap, or have the fallback widened, with one more test and the `hand` wording in `docs/REFERENCE.md` and `metrics.py` updated.

**For the person at ship**

- **Your step (R7):** run the paid `run-cases` for the `spec` skill's case and check that it passes. It doesn't replace a test the repo could run: `test_spec_marks_the_spec_after_its_wait` and the rule coverage tests check the skill's text.
- **Look first:** `_spec_trailer()` in `scripts/closing.py`, the sensitive path. The security review found that a failure there still only adds `spec=failed` and can't block a close.
- **Then:** `cmd_mark_spec()` and `hand_spec_counts()` in `scripts/sdlc.py`.
- **Published interfaces, as the approved spec has them:**
  - The `mark-spec` command and the `spec_hash:` frontmatter line (R5, R6; *Contracts touched*: Mechanism vs. judgment, Frontmatter).
  - The drift fields on a hand spec's `Sdlc-Spec` trailer (R8, R9; *Contracts touched*: Metrics trailers).
  - The `autopilot_overturned` and `read_on` fields in `retro`'s output (R12, R18; the Retrospectives entry under *Contracts touched* covers the first).
- **R16 wording:** the code labels a read in an `if` or `while` test, a `for` iterable or a `match` subject as `every run`. R16's literal "no ancestor" wording would call these `branch`. The test reviewer judged the code right about what actually runs and consistent with the Design.
- **Checked by named tests only:** the counting of autopilot's calls (R11, R12) and a hand spec's drift read from history (R10) were not exercised end to end.

- IMPACT: minor — adds the `mark-spec` command, drift figures for hand-written specs, an autopilot-overturned figure and `read_on` on surface keys, and nobody has to do anything differently.

**Undone items**

- UNDONE: A Tier 2 spec written by hand with `/sdlc:spec` and then built by the factory has a `decision.md`, so `factory_records.spec_counts()` gives a dict (with `draft: None`), never None, and R8's fallback to `hand_spec_counts()` doesn't run: its `Sdlc-Spec` keeps `model=hand` with no drift even when `mark-spec` recorded a `spec_hash:`. The spec scopes the fallback to `spec_counts()` returning None; extending it to `draft is None and not writer` would cover this case too. → seed: Give drift to a hand-written spec the factory built
- UNDONE: `autopilot.py`'s `note()` passes each line through `factory._placeholders()`, so an answer holding a path reads differently in `runs/autopilot.md` than on the ledger; a person who re-ticks such a line with autopilot's same answer reads as `overturned`. Rare, and stated in the spec's design; a fix would compare after the same placeholder pass, which core can't run. → dropped: a rare miscount that the spec's design already states, and core can't run the factory's placeholder pass to fix it
