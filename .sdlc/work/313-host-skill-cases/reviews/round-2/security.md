VERDICT: PASS

## Notes

All six changes kept from round 1 are made, and the rework adds nothing new that can be exploited.

**Kept changes**
- **Inconclusive host run (`landing.py`).** The landing now catches a host run that ended with no case failed but wasn't a clean pass:
  - `_case_record()` pulls out how `scope.json` is read, and `_case_inconclusive()` reads `inconclusive` from it.
  - `_cases_part()` sets the flag only for a note that ran.
  - The flag shows under the change's cases with the run folder (`_cases_shown()`), is a `cases` signal (`_cases_signals()`), and gets the "approved as shown" clause in `land_question()`.
  - It's pinned by `test_an_inconclusive_host_run_is_shown_signalled_and_approved_as_shown`.
- **Unread scope is due at the landing.** `_cases_due()` treats a host scope that didn't read (`unread`) as due, the same as a scope that names cases. `land_parts`, `land_signals` and `_land_readiness` all use it, so a scope that failed to read can't skip the cases step before the question or the risk signal.
- **Land skill (`SKILL.md`).** Line 102, the bullet near line 175 and the `cases` field list near line 69 all now name `unread`. This covers both the correctness item and the docs item.
- **Half-set test.** It's parametrised over scope-only and run-only and builds the half table line by line. It now asserts the config parses with `tomllib` and has the expected keys, so it can only pass because the table is half-set, not because it failed to parse.
- **`docs/REFERENCE.md`, `{out}`.** It now says the folder already holds `run-cases`' own `scope.json`, which `run` leaves in place and doesn't count as an earlier run.
- **`skills/ship/SKILL.md`, `cases`.** It now covers a host's `[cases]` and `unread`, and says `available: false` means the repo has neither.

**Trust boundaries in the rework**
- The cap shown in the landing question now comes from the host's `scope` output (`cap_usd`). A cap that isn't a number, or is a bool, falls back to the plugin's default. The cap is only shown and is never enforced. That is the existing contract, so it opens no new exposure.
- The `run:` path from a note now feeds one more read, the `inconclusive` flag, through the same `_case_record()`. The containment nit below still applies; its exposure is unchanged, a read-only boolean and a list of grader names.

**Nits from round 1, still true**
- NIT: plugins/factory/scripts/landing.py:222: refuse a note's `run:` path that resolves outside `.sdlc/reports/` before reading its scope.json {robustness S low}
- NIT: scripts/sdlc.py:4463: run a host's `scope` in its own process group and kill the group on timeout, so a runaway child isn't left behind {robustness S low}

`_case_record()` still joins `home / note["run"]` without a containment check. `_host_scope()` still calls `subprocess.run(..., timeout=...)` without `start_new_session` or a group kill.

**What I checked and ran**
- I read the diffs of the six reworked paths and the round-1 security review.
- The gate record `build/round-2.gate.md` shows the gate passed. I didn't run the gate myself.
- I ran three tests, and all passed: `tests/test_host_cases.py::test_a_half_set_table_runs_nothing` (both cases) and `tests/test_land.py::test_an_inconclusive_host_run_is_shown_signalled_and_approved_as_shown`.
