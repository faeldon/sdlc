VERDICT: PASS

The change passes. Each requirement with a test has one that would fail without the change, and the gate is green. I read the diff and the tests and did not run any tests. I also did not run the gate or any acceptance check.

- **CHANGE:** none.
- **DECISION:** none open. D1 and D2 in `decisions.md` are the builder's own entries, and both are already justified there. D1 puts `shown_used()` and `mark_shown()` in `train.py`, not `landing.py` as the spec's Design says. It is forced by the gate's 500 R6 line test, which requires a `landing.py` function that only `train.py` calls to live in `train.py`.
- **FINDING:** the spec's Verification says only one existing test needed new expected words. D2 records that two more existing tests began twice on one answer and now ask the question again between begins. That is the intended tightening, not a regression.

## Notes

- **Gate:** `build/round-1.gate.md` reads `GATE: PASS`, with `./check.sh --round --remote`, `Scope: round` and exit 0. I did not take a test count from it, because its output excerpt holds none.
- **R1:** `test_a_persons_answer_begins_one_train` is parametrized over the landed, put-back and left-out changes. Each case asserts the used words, the train's `began`, `/sdlc-factory:land`, no state file, no pull and the record unchanged.
- **R3:** `test_a_used_record_covers_no_change` asserts one refusal in the used words that names both changes and never says "didn't ask".
- **R4 and R6:** `test_a_begin_refused_before_its_train_leaves_the_answer` has nine cases, including cases unseen, checks unshown, a bring-up refused and a failed undo. Each asserts `train_began` is absent and a second begin then begins. The failed-undo case checks the "now reads as used" words.
- **R5:** `test_a_begin_that_cant_mark_its_answer_refuses` covers a failing write, a removed record and a rewritten record. It asserts no state file, no moved HEAD and the record unchanged.
- **R7:** `test_a_used_answer_holds_no_train_up` covers the train read, a marshal addition, `train --run` and `--by auto` and `--by autopilot` begins. It asserts the record bytes are unchanged.
- **R8:** `test_any_mark_reads_as_used` runs ten values, and the two `test_land_question.py` tests cover the marked record and a new question.
- **R10–R12:** the two autopilot tests exist, and `write_summary` reads `commit_notes` from `closes()`.
- **R14–R17:** the new tests in `tests/test_land.py` and `tests/test_land_base.py` exist, and `_strays_said` splits the paths as the spec describes.
- **Checks (`checks.md`):** the three sections are grep checks on prose, whitespace-tolerant. Each would fail if its docs were reverted, and none writes to the tree.
- **R9 check:** it greps `landing.py` for `marked used by train --begin --by person`. That phrase sits in the comment, but the comment wraps lines, and `grep -z` with `[[:space:]]+` handles the wrap. I didn't run it.
- **NIT:** `tests/test_train.py`, in `test_a_begin_refused_before_its_train_leaves_the_answer`: the "undo fails" case returns early. So the final second-begin assertion doesn't apply to it, which is fine. The case list mixes two behaviours in one parametrization, and a reader has to follow the early return. {tests S low}
