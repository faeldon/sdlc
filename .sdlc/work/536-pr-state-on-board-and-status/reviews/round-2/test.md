VERDICT: PASS

## Notes

- NIT: scripts/pr_reading.py:141: no test gives a reason longer than `WHY_MAX`, so the cut and its `…` are untested {tests S low}
- NIT: scripts/trackers/github.py:512: no test has `gh` exit 0 and print something that isn't JSON ("printed no JSON") {tests S low}
- NIT: .sdlc/work/536-pr-state-on-board-and-status/checks.md:30: the `approved` and `behind` greps of `docs/CONTRIBUTING.md` match words the file likely already held at HEAD (my count found three lines with one or the other). Grep the new signature, or the backticked `behind` phrase, instead {tests S low}

**Kept change and handed nit**
- The `docs/REFERENCE.md` rewording is made. It now says `status` and a running board each ask at most once every five minutes, and the phrase `checks.md` looks for is still there once the lines are joined.
- `tests/test_pr_reading.py:356` now asserts `PR_EVERY`, `PR_TIMEOUT` and `PR_LIMIT` as `(300, 10, 100)`.

**Reworked code**
- `remote_proposals()` now checks the change folders first, and walks the base branch's history only for a listed pull request with no folder here.
- `test_the_base_s_history_is_read_only_for_one_with_no_folder` covers it. It would fail against the round 1 code, which called `_ended_on_base` even when the only listed pull request had a folder here.
- The `AGENTS.md` and `docs/FEATURES.md` edits are wording only and need no test.

**`checks.md`**
- It has one section, "The docs say GitHub is read". I expect it to pass on this build and fail without the change. It only reads files, so it leaves the tree unchanged.

**The run**
- `build/round-2.gate.md` says `GATE: PASS`: `./check.sh --round`, scope round, exit 0, tree unchanged. The 80 output lines it keeps show plugin validation and no pytest count, so I can't quote one.
- I ran no tests; no finding rests on one.
- Some of my shell calls exited 75 because the machine's slots stayed short. Retries and direct file reads covered everything the verdict rests on.
