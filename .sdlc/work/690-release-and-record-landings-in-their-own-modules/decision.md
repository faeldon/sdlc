DECISION: READY

**Why:** The release and record landings now sit in `land_release.py` (791 lines) and `land_record.py` (939 lines), as the intent asked. All five round-1 reviews are `VERDICT: PASS`, with no open Critical or High finding. The security reviewer and the builder both found the syntax trees equal across all moved names. Pushes stay in `closing.py`. The push guard, the 100-line cap, the no-name-defined-twice check and `[review] sensitive` all cover the new files, and the builder showed each biting on a planted fault. The gate record is `GATE: PASS`.

**Open items:**
- Docs reviewer, NIT: `docs/CONTRIBUTING.md:570`. The `closing.py` row could point to the two new rows below it.
- Code reviewer, NIT: `scripts/closing.py:21`. The new docstring paragraph is long.
- Test reviewer, NIT: the proof that old proposals still finish is only in the builder's report, which is what the intent specifies.

**Decisions to confirm:**
- SETTLED: D1: The intent's Approach keeps the push contract in `closing.py` and `tests/test_skills.py`, and AGENTS.md's push rule names `_propose_release()` and `_push_record()` on purpose. A separate `test_the_docs_point_to_the_landing_modules` therefore checks the pointers without breaking the old test's rule. The code reviewer read it and raised nothing, and the gate passes.

**What the person should see at the landing:**
- SHOWN: The old-proposal proof (a release, a retrospective and a setup refresh proposed by the base commit's code, then finished by the new code) was a temporary test, since deleted. The report is its only trace. This matches the intent.
- SHOWN: `notes.md` files a bug the build found but didn't fix, because the change is a pure move. A direct landing's `--check` leaves out the `register` step its run takes when the register is on GitHub issues.

**For the person at ship:**
- Look first at `scripts/sdlc.py`'s two new loaders, `_load_land_release()` and `_load_land_record()`, and at the repointed calls in `sdlc.py` and `retro.py`.
- Then look at the `sdlc.closing.<name>` prefixes in the two new files, especially their push calls, and at `.sdlc/config.toml`'s `[review] sensitive`.
- The change touches no published interface. The core's two git pushes stay in `closing.py` with the callers `tests/test_skills.py` names, as the intent's *Contracts* section says.

- IMPACT: none — a pure code move between modules, with the same commands, reports and state files, so nobody holding the previous release has anything to do differently.

- UNDONE: [idea] A change's pull request and its direct landing in a module of their own, as 690 did for a release's and a record's. What 690's reading found: the pull request's code calls back into the rest of `closing.py` about 190 times, and the direct landing and the pull request call each other, so the two move together or not at all. Keep `_through_pr()`, `_save()`, `_forget_proposal()`, `proposed_entry()`, `adopt_proposal()`, `_drops_apart()` and `drop_clause()` in `closing.py`, which leaves `cmd_close()` one call into the new module (`_close_pr()`). The local merge stays: about 420 lines that belong beside the lock and the steps they run. The same guards 690 widened (`LANDING_WAYS`, `CORE_SOURCES`, `SDLC_BOUND`, the lifecycle tests' `MODULES`) take the new file. → seed: Move a change's pull request and direct landing into their own module
- UNDONE: [bug] A direct landing's `--check` leaves out the `register` step its run takes when the register is on GitHub issues (`_check_direct()` against `_finish_direct()`), so the question shows one step fewer than the run makes. Not changed in 690, a pure move. → seed: A direct landing's --check omits the register step its run takes on a GitHub-issues register
