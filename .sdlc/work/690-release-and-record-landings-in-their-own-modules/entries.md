# 690-release-and-record-landings-in-their-own-modules — entries

## [2026-12-30-49] [idea] Move a change's pull request and direct landing into their own module

Left undone by 690-release-and-record-landings-in-their-own-modules, carried forward when it landed: [idea] A change's pull request and its direct landing in a module of their own, as 690 did for a release's and a record's. What 690's reading found: the pull request's code calls back into the rest of `closing.py` about 190 times, and the direct landing and the pull request call each other, so the two move together or not at all. Keep `_through_pr()`, `_save()`, `_forget_proposal()`, `proposed_entry()`, `adopt_proposal()`, `_drops_apart()` and `drop_clause()` in `closing.py`, which leaves `cmd_close()` one call into the new module (`_close_pr()`). The local merge stays: about 420 lines that belong beside the lock and the steps they run. The same guards 690 widened (`LANDING_WAYS`, `CORE_SOURCES`, `SDLC_BOUND`, the lifecycle tests' `MODULES`) take the new file.
See .sdlc/work/690-release-and-record-landings-in-their-own-modules/notes.md in its commit.
Raised 2026-12-30.

## [2026-12-30-50] [idea] A direct landing's --check omits the register step its run takes on a GitHub-issues register

Left undone by 690-release-and-record-landings-in-their-own-modules, carried forward when it landed: [bug] A direct landing's `--check` leaves out the `register` step its run takes when the register is on GitHub issues (`_check_direct()` against `_finish_direct()`), so the question shows one step fewer than the run makes. Not changed in 690, a pure move.
See .sdlc/work/690-release-and-record-landings-in-their-own-modules/notes.md in its commit.
Raised 2026-12-30.
