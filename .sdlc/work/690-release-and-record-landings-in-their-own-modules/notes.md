# Notes

> What the build of 690 left to file, and what its reading of `closing.py` found.

## To file

- [x] [idea] A change's pull request and its direct landing in a module of their own, as 690 did → seed: 2026-12-30-49
  for a release's and a record's. What 690's reading found: the pull request's code calls back
  into the rest of `closing.py` about 190 times, and the direct landing and the pull request call
  each other, so the two move together or not at all. Keep `_through_pr()`, `_save()`,
  `_forget_proposal()`, `proposed_entry()`, `adopt_proposal()`, `_drops_apart()` and
  `drop_clause()` in `closing.py`, which leaves `cmd_close()` one call into the new module
  (`_close_pr()`). The local merge stays: about 420 lines that belong beside the lock and the steps
  they run. The same guards 690 widened (`LANDING_WAYS`, `CORE_SOURCES`, `SDLC_BOUND`, the
  lifecycle tests' `MODULES`) take the new file.
- [x] [bug] A direct landing's `--check` leaves out the `register` step its run takes when the → seed: 2026-12-30-50
  register is on GitHub issues (`_check_direct()` against `_finish_direct()`), so the question
  shows one step fewer than the run makes. Not changed in 690, a pure move.

## Found on the way

- `_others_commits()` stays in `closing.py` though only the two new modules call it now: both
  share it, so it is what the ways share, as the intent keeps it.
- `tests/test_modules.py`'s `test_the_docs_point_to_the_new_modules` isn't given the two new files:
  it requires AGENTS.md to name none of a module's functions `sdlc.py` doesn't call, and AGENTS.md's
  push rules name `_propose_release()`, `_push_record()` and the rest, as `tests/test_skills.py`
  holds them. `test_the_docs_point_to_the_landing_modules` checks the two pointers instead.
