VERDICT: PASS

## Notes

The kept change is done:

- **Inconclusive run with the host's own `run:`:** `_run_host_cases()` now appends `run-cases`' own `run:` after the host's. `cases_note_lists()` and `read_cases_note()` both take the last `run:`, so the landing finds the right `scope.json`.
- **Pass or failed case:** a note that names its own run is still left as it is.
- **Docs and test:** `REFERENCE.md` describes the new behaviour. The new test goes from `run-cases` through to `_cases_part()`.

I found nothing the rework broke. The three nits from round 2 are still true:

- NIT: scripts/sdlc.py:4474: a very large integer `cap_usd` (such as `10**400`) makes `math.isfinite()` raise `OverflowError`, so `preflight` would print a traceback instead of reporting the scope as unread (R8) {robustness S low}
- NIT: scripts/sdlc.py:4696: `cases_note_lists(last)` has already matched `CASES_RE` by this point, so the second match's `if said else last` branch can never run {style S low}
- NIT: skills/ship/cases.md:11: "capped at the part's `cap_usd`" doesn't fit two host cases: an `unread` part has no `cap_usd`, and a host's cap is shown but never enforced {docs S low}

**Done well:** the fix is one condition where the note is written, with a comment saying why this one case differs. Neither reader of the note needed to change.

**What I ran:**

- The round 3 gate record is `GATE: PASS` (`./check.sh`, exit 0). The part of the output it keeps shows no test count.
- In the foreground, `tests/test_host_cases.py::test_an_inconclusive_note_naming_its_run_still_reaches_run_cases_folder`: 1 passed.
