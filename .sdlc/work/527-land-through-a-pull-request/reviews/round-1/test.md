VERDICT: CHANGES

- CHANGE: tests/test_pull_request.py:945: R16's "a new `Close` for a moved base alone keeps the first one's measured trailers" has no test that would fail without it. I replaced `_kept_trailers` in memory with a fresh `measure_change()` and `test_a_second_change_is_refreshed_after_the_first_merges` still passed, because both measurements give the same lines in this fixture. Make a second measurement differ, for example by patching `measure_change` to return a distinct `Sdlc-Totals` line on the refresh run. Then assert that the new `Close` still carries the first one's lines, and that a change shipped again carries the new ones.
- CHANGE: tests/test_pull_request.py:1408: R22 says a changed deploy **or cleanup** command always asks, but only a changed deploy is tested. No test changes `close_cleanup` after the first yes, so comparing only `deploy` in `_covered()` or in `_finish()` would go unnoticed. Add the cleanup case: propose with `CLEAN`, then change the cleanup command on the base and merge. Assert that the run refuses and runs nothing, and that `--check` then gives `asks: true` with the new command in the question.
- CHANGE: tests/test_pull_request.py:1358: R22's preview is untested where the fast-forward deletes files from the main checkout (Design, *The question*). No PR-mode test reads `deletes` or the lines `_base_moves()` adds (`scripts/closing.py:3083`), so the yes could stop naming the deleted files and every test would pass. Propose a change that removes a tracked file and assert that `--check`'s `preview` and `deletes` name it. Also assert that a merged change whose base commit isn't fetched yet says `deletes.unknown`.

## Notes

- NIT: tests/test_pull_request.py:122: R2's test asserts no `gh pr` call, but `proposal(None)` goes through `gh api graphql`, so a local close calling it would pass; also assert `not fake.ran("api", "graphql")` {tests S med}
- NIT: scripts/closing.py:2862: no test runs a PR-mode close in the plugin's own repo, so neither handoff (propose, or finish with `--unrecorded` passed on) is exercised {tests M med}
- NIT: scripts/sdlc.py:6927: dropping a change that was pushed but has no pull request yet (`_undroppable()` with no `number`), and then closing that drop, has no test through a real stopped run {tests S med}
- NIT: scripts/sdlc.py:4970: no test gives `proposal_said()` a `mergeable: "conflicting"` reading, only the `problem: "conflict"` one {tests S low}
- NIT: scripts/closing.py:3115: `_part_closed()`'s second case, closed on the base with its worktree still here, has no `pr-check` test {tests S low}

**Well covered**
- R1 and R3 to R15, R17 to R21, and R23 to R30 each have tests that drive a real bare remote and the fake `gh`.
- The push guard in `tests/test_skills.py` is shown to fail on each planted fault.
- The lifecycle tests build each state from a real proposal.

**Checks in `checks.md`** (I ran neither)
- *the docs describe landing through a pull request*: I expect it to pass, and to fail without the doc edits. It joins lines before grepping, so a rewrap doesn't break it.
- *a local close's tests are unedited*: I expect it to pass. Reverting the change wouldn't fail it, but editing any of the five files would, which is what R2 asks to guard.

**The gate and what I ran**
- `build/round-1.gate.md` says `GATE: PASS` for `./check.sh --round`, exit 0, scope round. The lines it keeps show no test count.
- I ran one named test, `tests/test_pull_request.py::test_a_second_change_is_refreshed_after_the_first_merges`, with `_kept_trailers` replaced in memory and no file edited.
    - The first run failed only because my own debug print went into the JSON the test reads.
    - With the print sent to stderr, it was 1 passed.
