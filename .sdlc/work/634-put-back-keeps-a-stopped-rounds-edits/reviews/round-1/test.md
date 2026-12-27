VERDICT: PASS

I read the diff and the gate record, and I didn't run any tests myself. The change covers all ten requirements.

## Notes
- **R1:** `test_a_put_back_reads_the_record_s_refusal` stubs `_amend_record` to refuse. `--eject` exits 1 with the refusal's words and HEAD unchanged. `--stop` lists it as a problem. It also covers a refusal from the eject's or stop's own amend after the move, which goes into `problems`.
- **R2, R4, R8:** `test_a_put_back_keeps_the_train_s_patches` (581's running-round case) now asserts these on `--stop`:
  - HEAD~1 is the pre-train commit's parent.
  - HEAD's `bb.txt` equals the pre-train copy.
  - `git status --porcelain` is exactly `M bb.txt`.
  - There is no `Patched (patch-1)` paragraph in HEAD's message.
  - Each `put_back` entry carries `edits`, with the paths and the tree's content checked.
  - The case fails on the old code, which reports "couldn't put … back".
- **R3, R4:** `test_an_eject_carries_a_stopped_round_s_edits` uses a builder that edits `bb.txt` and then raises a decision, so the round stops. It asserts `state: ejected`, that the edit is the only dirty path, and that `ejections.jsonl`, `land-step.md` and `land-train.md` are in HEAD.
- **R5:** `test_a_put_back_carries_done_and_left_rounds_together` covers a done round plus a left one.
- **R6:** `test_left_edits_that_cannot_apply_refuse_naming_them`, with a clashing builder.
- **R7:** `test_a_refused_reset_gives_the_edits_back`.
- **R9:** `test_amend_record_leaves_what_it_is_told_to`, a unit test.
- **R10:** the section in `checks.md` greps the README and `tests/test_train.py`. It joins and squeezes whitespace first, so a rewrap won't break it. It leaves the tree unchanged and should fail if either text is reverted. I did not run it.
- **Gate:** `build/round-1.gate.md` is `GATE: PASS` with `Scope: round`, exit 0, tree unchanged. I didn't read the test count in it.
- **Git-call bound:** `TRAIN_GIT_BOUND` goes from 546 to 547, with the reason in the comment. That follows from the one added `git status` in the put-back.

- NIT: tests/test_train.py:7545: the R1 test is long and does several things (eject refusal, stop refusal, and two after-move cases in a loop), so a failure is hard to localise {tests S low}
