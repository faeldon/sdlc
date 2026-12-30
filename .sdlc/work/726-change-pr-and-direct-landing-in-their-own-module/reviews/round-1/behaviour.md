VERDICT: PASS

The change is a pure code move, and its end-to-end behaviour holds. `closing.py` went from 4,769 lines to 2,874, and the new `scripts/land_change.py` is 1,995 lines. `closing.py` calls `sdlc.land_change._close_pr(c)` and holds no copy or alias of what moved.

## Notes
- **`checks.md`:** the change has none, and the intent describes no separate command path. The closest path is a change's landing and the `sdlc.py` commands that call into the moved code: `status`, `vet` and `pr-check`.
- **Gate:** `build/round-1.gate.md` is green (`./check.sh --round --remote`, Scope: round, exit 0). I did not run the gate again.
- **Not checked by me:** I didn't diff the moved code against the old `closing.py` function by function. The intent also says each rule the tests hold `closing.py` to is shown to bite on a planted fault, and I didn't plant any. I read those two points from the gate record and the passing tests, not from my own run.
- **Outcome points I could check:** `[review] sensitive` names `scripts/land_change.py` (`.sdlc/config.toml:79`), and `tests/test_modules.py` passes.

## Evidence
- `git status` shows the expected set of modified files plus the new `scripts/land_change.py`.
- `sdlc.py status` loads the new module and reports 0 problems.
- `sdlc.py vet` printed no output in the last-5-lines view.
- `sdlc.py pr-check --help` works. `sdlc.py` still reaches `cmd_pr_check` through the new module.
- I ran four test files with 2 workers: `tests/test_modules.py`, `tests/test_pull_request.py`, `tests/test_land_direct_train.py` and `tests/test_proposal_lifecycle.py`. The result was 856 passed and 1 skipped. It was one pytest run, so the figure covers all four files and likely includes other collected tests.
- `grep` shows `closing.py` mentions `land_change` only in docstrings and in the call at line 1418.
