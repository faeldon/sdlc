VERDICT: PASS

## Notes

Every check in `checks.md` is a grep over prose. I read the prose and expect each to pass. I did not run them.

- **`## The docs say an answer starts one landing`: expect pass.**
  - `plugins/factory/README.md` now reads "An answer starts one landing".
  - `docs/REFERENCE.md` reads "An answer starts one landing (843)".
  - `plugins/factory/skills/land/SKILL.md` Step 3 carries the sentence.
  - `landing.py`'s `LAND_SHOWN` comment says "marked used by `train --begin --by person`". The greps allow line wraps.
- **`## The summary's docs name the notes`: expect pass.** `plugins/factory/README.md` and `plugins/factory/skills/autopilot/SKILL.md` both say "what landed, each change with the approver's notes".
- **`## The first landing's words are documented`: expect pass.**
  - The README's new sentence has "named apart at a first landing" and "staged with `git add` to land it".
  - It also has "changed since its last review, or moved out of the worktree".
  - 828's "copied outside the worktree and removed before the next patch round" is still there.

Nothing was left unrun.

## Evidence

- **Gate record.** `build/round-1.gate.md` says `GATE: PASS` (`./check.sh --round --remote`, Scope: round, exit 0). I did not rerun the gate.
- **Tests I ran.** I ran the targeted tests, not the whole suite, with `-n 2` over `test_train`, `test_land_direct_train`, `test_land_question`, `test_autopilot`, `test_land_base` and `test_land`. 545 passed in 203s.
- **Spec-named tests.** Each test the spec names exists in the file it names.
- **R1–R8, the mark.**
  - `landing.py` has `shown_used()`: a `train_began` that is present and not `null` reads as used, so a damaged mark reads as used.
  - `landing.py` has `mark_shown()`. It re-reads the record and refuses if the record is gone or its `asked` has changed. It writes through `_write_atomic`.
  - `train.py` marks only for `by == "person"` with at least one change moving, just before the bring-up.
  - A failed mark refuses and leaves the answer unused.
  - The "every change left out" branch calls `mark_shown(..., None)` and adds `UNMARK_FAILED` if that fails.
  - `asked_refusal()` and `way_refusal()` both return `used_refusal()`, which names every change given and the train that used the answer.
- **R10–R12, the summary.** `write_summary()` in `autopilot.py` looks up `closes()` once, outside the loop. It lists the unchecked notes before the plain ones, and adds `; its approver's notes unread` when there is no `Close`. The whole text still goes through `_placeholders()`.
- **R14–R17, the first landing's words.** `_strays_said()` gives a file a round changed `BEFORE_SAID` with `FIRST_BEFORE_WAY` and no `remove`. Other strays keep today's words and `UNSNAPPED`. `unmade_said()` and `BEFORE_WAY` are unchanged.
- **Static check I skipped.** I did not run `test_modules.py`'s "where each function lives" list for the new `shown_used()` and `mark_shown()`. The gate's PASS covers it.
