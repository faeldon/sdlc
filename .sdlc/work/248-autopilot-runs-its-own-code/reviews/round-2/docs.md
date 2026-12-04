VERDICT: PASS

The docs still tell the truth after this diff. Both round-1 nits are still true. The two kept test changes are done, and they are test changes, not doc findings. I didn't run the tests.

## Notes
- NIT: plugins/factory/README.md:553: the `guards` comment doesn't say the plugin's own code is held whatever `guards` says. The paragraph at line 670 says so, so a reader of the config block could still miss it. {docs S low}
- NIT: plugins/factory/README.md:~690: the paragraph about the run ending has a short line left over after the inserted text ("The run ends then, or when no candidate is left, or on a"). It reads fine, but the rewrap is untidy. {docs S low}

**Done well:**
- Both kept test changes are in place.
  - `test_a_train_in_flight_is_cancelled_once_when_the_code_changes` asserts exactly one `train --cancel` and no new `train --begin` after it.
  - `test_the_running_code_cause_names_five_paths_at_most` and `test_the_code_changed_reason_names_five_files_at_most` each exercise the five-path cap with six paths.
- The README now states the hold-whatever-`guards`-says rule, the digests taken at `--begin`, and the run ending when its code changes.
- `AGENTS.md`'s Autopilot paragraph matches that behaviour.

**Read:**
- `AGENTS.md`, `plugins/factory/README.md` (lines 545–560 and 660–700), the diff of `autopilot.py`, and `tests/test_autopilot.py` (lines 2313–2470).
- The other named docs (`README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`) show no changes in `git status`, and I found no claim in them that the diff falsifies.
- Commands run: `git status`, `git diff` (filtered with grep), `sed`.
