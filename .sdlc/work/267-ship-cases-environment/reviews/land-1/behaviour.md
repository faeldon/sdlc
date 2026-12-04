VERDICT: PASS

The change does what its Approach and Outcome say. I read the diff and ran the tests it adds: the sandbox-vs-skill classification, `in_place()` with an unreadable `.git`, and the retro test. All pass. I did not run the paid `factory.py cases 267`; the intent leaves it to the person as Verification.

## Notes
- `checks.md`: none exists, so there are no acceptance checks to read.
- **Gate:** `build/round-1.gate.md` shows `GATE: PASS` after attempt 2. Attempt 1 failed on the retro test, which the change then fixed.
- **`_environment_run()`:** it now calls a failed run `environment` only when the git marker appears and no later `sdlc.py` call came back without an error. `test_a_run_past_the_sandbox_is_not_environment` covers a run that stays stuck, a call that errors after the marker, a call before the marker, and a run that gets past it.
- **`in_place()`:** an unreadable `.git` now counts as in place instead of raising. A missing `.git` still means not in place.
- **Fixture and grader:**
  - The fixture gets a real `drafts.py`, with `reopen()` using `pop`.
  - F1 now names that bug, with `drafts.py:11` as its evidence.
  - The grader also accepts `fix F1, then commit this`.
- **Open question in the intent:** `ship-behaviour` does not pass by skipping ship's first command. The builder's notes say its traces show `preflight` running. I did not re-read the traces.
- **Not run:** `factory.py cases 267`, for the cost.

## Evidence
$ uv run --group dev pytest tests/test_evals.py tests/test_update.py tests/test_retro.py::test_a_hosts_retrospective_never_mentions_the_cases -q -n auto
$ grep -n "^GATE\|^## Attempt" .sdlc/work/267-ship-cases-environment/build/round-1.gate.md
