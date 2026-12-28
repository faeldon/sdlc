I'm finishing the round-1 review: I've read the diffs and the build record, and I'm now writing up the verdict.

VERDICT: PASS

I found no Critical or Required issues. I took the gate's result from `build/round-1.gate.md` (11,054 passed, 94 skipped) and did not run it or any other test myself.

## Notes
- Requirements walked:
  - **R1–R4 (landing):** `landing_reviewers()` and `trim_round()` check every condition of R1. These are the full depth, the newest round's `PASS` behaviour reply not listed in `unrun`, no done patch round, and a current `PASS` gate. They also require no red attempt in any `land-*.gate.md` and no red train gate entry. A resolved conflict still returns `unskipped(run)`. The left-out reasons reach `land-verdicts`, `runs/land-step.md`, the board's landing card and the `Review:` line in `land_blocks()`, and none of them is a signal.
  - **R5–R8 (patch rounds):** `raised_roles()`, `no_review_why()`, the slimmed `train_round_reviewers()` and the new question and preview wording are all there.
  - **R9–R11 (light depth):** `light_reviewers()` drops `test`, and `depth()` ignores `test` replies when judging whether a run went beyond `[light]`.
  - **R12–R16 (UI reviewers):** the base shot set, the byte comparison, the vouched left-out record and the `verdicts` handling are all there. The base set lives outside the `<label>/<role>` layout, so ship's `_current_shots()` doesn't read it.
- The new tests named in the spec exist in the diff, including the forged left-out record test, `test_a_forged_left_out_record_reads_as_none`.
- NIT: `plugins/factory/scripts/factory.py:~16090`: `record_ui_left_out()` reads and then rewrites the shared `build/round-N.left-out.md`. The ui and ux reviewers can run at once, so one line could be lost. The result is safe: the lost role is still expected, so its review reruns and records again. A short comment saying so, or an append, would settle it. {robustness S low}
- NIT: `plugins/factory/scripts/landing.py:~710`: `land_parts()` now reads `_rounds_at_depth()` even when `root` and `cfg` are None, which it didn't before. Only `trim` needs that reading in that case. {refactor S low}
- Done well:
  - Every trim errs towards running the review. An unreadable record, a missing base file, or an unvouched left-out record all keep the review.
  - Each left-out reviewer gets a stated reason that reaches the person on the board and in the landing question.
  - The base set is kept clear of the `<label>/<role>` layout, so it can't be mistaken for a round's screenshots.
- I ran no tests, and I didn't run any `checks.md` section.
