VERDICT: PASS

## Notes

I read each check in `checks.md` and ran none of them. This round edited only `docs/REFERENCE.md`, the factory README, `factory.py`, `register_github.py` and the tests, and none of those touches the text the checks grep.

- **`intent-leaves-its-own-issue-off-closes`:** I expect it to pass. It greps `skills/intent/SKILL.md`, which the round left alone.
- **`triage-says-it-adopts`:** I expect it to pass. It greps `skills/triage/SKILL.md`, which is unchanged.
- **`reference-names-the-filed-issue`:** I expect it to pass. The REFERENCE edit only reworded the ledger sentence. The phrases the check counts ("held on that issue itself", "no second issue", "body is never read", "kept below `<!-- sdlc:filed -->`") were not touched.
- **`contributing-names-the-tracker-calls`:** I expect it to pass. `docs/CONTRIBUTING.md` is unchanged.

One residual risk, with no test behind it. `view()` now adds a `problems()` line for an adopted issue with no entry. If an `adopt:<id>:<N>` key stayed in `REGISTER_SENDS` after its run finished, with the issue still open but holding no entry, `vet` would keep reporting that problem. The builder's tests cover the stopped-run window and the rerun that clears it. They don't cover a key left behind. I'm not raising it as a change.

## Evidence

- I read `build/patch-1.md` and the code diff against `82e3c46…` for the five changed paths. The diff shows two behaviours:
  - **D5 (`factory.py`):** `record_filed_issue()` now records the change's own issue in the ledger when `closes` reports `filed_unread` with "isn't open in the register", as well as on `filed`.
  - **D6 (`register_github.py`):** the new `adopting()` collects the issue numbers named by `adopt:<id>:<N>` keys. `view()` takes that set and ignores a body's seed marker on those issues. Every call to `view()` that has a root passes the set.
- The gate record `build/patch-1.gate.md` says `GATE: PASS` (`./check.sh --round --remote`, exit 0). I did not run the gate again.
- I ran `uv run --group dev pytest -q -n 1 tests/test_register_github.py -k "adoption or closed_before_start or planted or filed_unread or filed_issue"`. All 10 tests passed. They include `test_a_pending_adoption_ignores_a_planted_seed_marker` and `test_an_own_issue_closed_before_start_keeps_its_signal`.
- The spec's end-to-end path is the register and landing flow. The new tests drive it through `start`, preflight and the landing's `issue` signal, and they passed.
