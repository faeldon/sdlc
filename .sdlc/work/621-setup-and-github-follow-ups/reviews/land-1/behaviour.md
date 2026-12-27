VERDICT: PASS

The spec names no end-to-end command, so I ran the closest path: the change's own tests against the fake `gh`. I did not run the gate.

## Notes
- `checks.md` does not exist for this change, so there are no acceptance checks to read.
- The round-2 gate record (`build/round-2.gate.md`) is `GATE: PASS` for `./check.sh --round --remote`, with `Scope: round`.
- Paging: `_authors()` reads up to `LAND_PAGES` pages. It stops when the window ends (a short page) or `LAND_TEAM` authors are seen. It reports `capped` only when it stops at the cap. `closing._land_facts()` passes `enough=LAND_TEAM`, and the `land_advice()` wording and CONTRIBUTING.md match.
- Refused base: `drafts.md` asks for the base when `git.base_source` is `refused: <why>`. `cmd_readiness()` now reports `git.base` as `missing` and required when the base is null, so setup is run for it.
- Narrowed `there()`: `post_verdict()` now holds only when the newest verdict equals this call's verdict, ref and why. `post_notes()` has its own `_notes_posted` check. I read both and saw no sign of a double post, because a post that did land still matches.

## Evidence
I ran `pytest tests/test_readiness.py tests/test_register_github.py tests/test_pull_request.py -n 2` in the worktree. The result was 652 passed, 1 skipped, exit 0. These files hold the new tests: the two-page and cap tests for `land_facts`, the readiness test for a refused base, and the stop-and-rerun tests for verdicts and notes. I did not run the whole suite; the gate record covers it.
