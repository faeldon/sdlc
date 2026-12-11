VERDICT: PASS

- DECISION: [default] A real round that changes `evidence_problems` picks 32 test files, not the 20 in `notes.md`'s "after" column (R5 cap 21). It lives in `evidence.py`, which has no `main()`, so `select()` keeps the process-starting tests, while `select_names()` assumes every script has a `main()`. Recommend accepting it and reading the table with that in mind.
  - OPTION: accept as built — it follows the spec's Design and R4; the table and R5's cap understate what a round runs for modules loaded by path
  - OPTION: have `select_names()` find each name's script and apply the `main()` test — the bound would measure what a round really runs; the caps for `evidence_problems` and `cmd_ready` would need raising
  - OPTION: apply R4's entry-point rule to modules loaded by path too — a bigger cut for factory rounds; changes R4, so it needs a spec change
  - WHY: R4 keeps these tests for a script with no `main()`, and the Design says `select_names()` takes each script as having one; `notes.md` already lists the wider rule as a follow-up

## Notes

**End-to-end path.** I ran `.sdlc/round-tests.py` as `round-check.sh` does, with `SDLC_CHANGED` and `SDLC_FORK` set, in a scratch clone carrying the change. Each case added one `pass` line to one definition:

| Definition edited | Files picked |
|---|---|
| `evidence.py:evidence_problems` | 32 |
| `factory_records.py:queue_order` | 25 |
| `factory.py:queue_order` | 13 |
| `parking.py:cmd_ready` | 25 |
| `sdlc.py:render_issue` | 9 |
| `sdlc.py:folder_ignores` | 62 |
| `sdlc.py:_resolve_trunk` | 39 |
| `pyproject.toml` (unmapped) | `tests/` |

- The counts include `tests/test_round_tests.py`, which D2 leaves out of the R5 caps.
- R5's first sentence says `select_names()` picks as `select()` does. That doesn't hold for definitions in a script without `main()`, which is the decision above.
- `queue_order` has a copy in both `factory.py` and `factory_records.py`. I edited each alone, never both together.

**Spec Verification.**
- `tests/test_round_tests.py` passes (47 tests) and `tests/test_windows.py` passes (247).
- The boundary `git diff --stat` prints nothing.
- I did not run `./check.sh`. The round's gate record (`build/round-1.gate.md`) is green with `Scope: round`, so the full suite runs at the landing.

**checks.md.** The change folder has none, so there are no acceptance checks to read.

**R5 caps and R4.** D1 set the caps and put rule (e) on the bounded reach. I treated both as settled.

**R6 corpus.** It has three cases, and every failing file is in `ALWAYS`. It therefore can't show whether the narrower selector misses anything, as `notes.md` also says.

## Evidence

$ uv run --group dev pytest -q tests/test_round_tests.py
$ uv run --group dev pytest -q tests/test_windows.py
$ git diff --stat "$(git merge-base HEAD "$(git rev-parse --abbrev-ref origin/HEAD)")" -- round-check.sh plugins/factory scripts .sdlc/config.toml
$ python3 <tmp>/tmp.ZhPBoRk3gB/drive.py <tmp>/tmp.Z4EIkLcf0q/c
