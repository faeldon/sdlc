# Decisions

- [x] D1 (builder round 1, default): Update the three test stand-ins that take today's arity so they pass close's kept text through, as R17's parameters need: `measure(main, branch, cfg, *kept)` and `racing(..., at=None, kept=None)` in `tests/test_register_lands.py`, and `pausing(main, branch, cfg, *kept)` in `tests/test_train.py`. Their assertions are unchanged. Going ahead with this unless told otherwise. → settled by the approver: R17's parameters need the three test stand-ins to take the kept text, and the 3-argument stand-ins would otherwise break `_step_measure`. No assertion changed, and the test and code reviewers found every requirement still tested.
  - OPTION: pass the new argument through the stand-ins — the spec's parameter design as written; three test helpers gain an argument, and R19's "pass unchanged" holds for every assertion but not word for word
  - OPTION: keep the kept texts on a per-run module holder instead of parameters — the stand-ins stay untouched; adds module state that `tests/in_process.py` must exempt, and departs from the spec's design
  - OPTION: leave `measure_change` and `_branch_register_plan` reading by name — no test edits; `intent.md` is still read about five times a close, so R17's count of at most two fails
  - WHY: R17 asks for the parameters, and R19 lists those files as passing unchanged; with the parameters, a 3-argument stand-in raises inside `_step_measure`'s catch-all and breaks the register tests, so one of the two has to give
  - REASON: spec
- [x] D2 (builder round 1, default): Leave the never-ran record (`NEVER_RAN`) out of `RECORD_NAMES` and read it alone. The R8 test allows exactly that one name, and `GIT_PER_CHANGE` is set to the measured 16 instead of 15. Going ahead with this unless told otherwise. → settled by the approver: leaving `NEVER_RAN` out of `RECORD_NAMES` keeps 490's pinned rule that only `run_records.py` names it. `GIT_PER_CHANGE` at the measured 16 is still far below the old 42, and the gate is green on it.
  - OPTION: leave it out of the batch — keeps 490's rule that only `run_records.py` names it; costs one process a factory change, for a record nothing has written since 642
  - OPTION: add a tuple of its path constants to `run_records.py` — every record joins the batch; breaks the spec's "`run_records.py` gains nothing"
  - OPTION: change 490's test to allow the name in `retro.py` — one process a change saved; loosens another change's pinned rule
  - WHY: R8 asks for every constant passed to `show()`, and `test_the_never_ran_record_decides_nothing` (490 R4) forbids naming this one outside `run_records.py`; the gate refused the first build on it
  - REASON: spec
- [x] D3 (builder round 1, default): Read the parents a `since` cuts off with `show -s -z --format=%H%x00%B`, framed by NUL and keyed by full id, rather than the spec's `show -s --format=%x1e%B`. Going ahead with this unless told otherwise. → settled by the approver: R13 requires a body holding `\x1e` to read correctly. NUL framing keyed by full id meets that with the same one process, and the security review confirmed a commit body can't hold NUL. The code and test reviews found the walk equal to the per-change reading.
  - OPTION: NUL framing keyed by full id — a body holding `\x1e` can't split a record; the same one process
  - OPTION: `%x1e` framing as the spec words it — matches `_window_trailers()`; a cut parent whose body holds `\x1e` would be misread
  - WHY: R13 requires a body holding `\x1e` to read correctly, and NUL is the one byte a commit body can't hold
  - REASON: spec
