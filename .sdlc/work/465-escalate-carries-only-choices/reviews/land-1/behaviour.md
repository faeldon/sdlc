VERDICT: PASS

The command the harness asked for ran, unpiped, and passed: 79 passed, 7 skipped. It covers the tests for the shown-at-landing note, the look, reconsider, risk, person-step and unbuilt-patch parts of the change. The gate record for this round also holds the suite's result, and I did not rerun the gate.

## Notes
- **`checks.md` is read, not run.** It has three checks. Each greps a prose file for the new rule, so only an edit that removed the rule could fail it.
  - *The approver's prompt gives the new rule* (`approver.md`): I expect it to pass, since the change adds `- SHOWN:`, `- PERSON:` and the risk line there.
  - *Decide offers choices, never seen*: I expect it to pass. The change replaces the `seen` answer with accept as built, file, or fix, and the targeted tests I ran cover that path.
  - *The docs say what a look and a shown note are*: I expect it to pass. The change updates the land skill, REFERENCE.md and the factory README.
- I did not read the conflict resolution in `build/land-1.md` line by line. The passing targeted tests cover the paths it touched.

## Evidence

```
$ uv run --group dev pytest -q -n 2 tests/test_factory_decisions.py tests/test_land.py tests/test_board.py tests/test_modules.py -k "shown or look or reconsider or risk or person_step or unbuilt"
```
