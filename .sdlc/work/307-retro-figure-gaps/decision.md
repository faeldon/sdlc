DECISION: READY

**Why:** All five reviewers passed round 4, and the round 4 gate (`./check.sh`) is green. D1, which was the reason for the earlier escalation, is now your decision. `sdlc.with_hand_spec()` builds it as you answered, `plan.md` explains the departure from the Design's sentence, and tests cover both the fallback and its spec-writer exclusion. This assumes your R7 `run-cases` step is done at the landing.

**Open items**

No CHANGE is unresolved. These low-value nits remain:
- code: `_autopilot_calls()` compares answers as exact text, so a reworded confirmation can count as `overturned`.
- code: `cmd_mark_spec()` repeats checks from `cmd_upgrade()` and the frontmatter bounds code from `_stamp()`.
- security: `mark-spec` follows a symlinked `spec.md`.
- test: no test covers `mark-spec`'s refusal when `intent.md` has no frontmatter block.
- test: no test gives `hand_spec_counts()` a `spec_hash:` that isn't an object id.
- docs: "read from the change's branch alone" in `docs/REFERENCE.md` no longer covers a hand spec's drift.
- docs: the hand-spec sentence in `docs/REFERENCE.md` and `scripts/metrics.py` says "alone" and then adds fields.

**Decisions to confirm**

None. D1 is decided, and there are no open defaults or blocking lines.

**For the person at ship**

- **Your step (R7):** run the paid `run-cases` for the `spec` skill's case and check that it passes. It doesn't stand in for a repo test: `test_spec_marks_the_spec_after_its_wait` and the rule-coverage tests already check the skill's text.
- **Look first:** `_spec_trailer()` in `scripts/closing.py`. A failure there still only adds `spec=failed` and can't stop a close.
- **Then:** `with_hand_spec()`, `hand_spec_counts()` and `cmd_mark_spec()` in `scripts/sdlc.py`.
- **Published interfaces you already approved:**
  - The `mark-spec` command and the `spec_hash:` frontmatter line: spec R5 and R6, and *Contracts touched*.
  - Drift fields on a hand spec's `Sdlc-Spec` trailer: R8 and R9, *Contracts touched*, and your D1 answer for specs the factory built.
  - `autopilot_overturned` and `read_on` in `retro`'s output: R12 and R18.
- **R16 wording:** the code labels a read in an `if` or `while` test, a `for` iterable or a `match` subject as `every run`. R16's literal "no ancestor" wording would call these `branch`. The earlier review judged the code right about what actually runs.

- IMPACT: minor — adds the `mark-spec` command, drift figures for hand-written specs, an autopilot-overturned figure and `read_on` on surface keys, and nobody has to do anything differently.

**Undone items**

- UNDONE: `autopilot.py`'s `note()` passes each line through `factory._placeholders()`, so an answer holding a path reads differently in `runs/autopilot.md` than on the ledger; a person who re-ticks such a line with autopilot's same answer reads as `overturned`. Rare, and stated in the spec's design; a fix would compare after the same placeholder pass, which core can't run. → dropped: a rare miscount that the spec's design already states, and core can't run the factory's placeholder pass to fix it
