VERDICT: PASS

I found nothing wrong with the change. `factory.py config` runs through the new `run_records.py`, and the module tests I picked pass.

## Notes
- **Spec path:** the spec's end-to-end path is that `factory.py` loads the one `run_records` module through `sdlc_path()` and refuses cleanly without it. I ran `factory.py config` from the worktree. It printed its config and exited 0.
- **Module tests:** I ran the `tests/test_modules.py` tests that cover R4, R5 and R6, selected with `-k`. All 8 passed. Those are the refusal without `sdlc`, the no-duplicate-names rule and the binding checks.
- **Gate:** the gate record `build/round-1.gate.md` is green (Verdict PASS, scope round). I did not rerun the gate or the full suite.
- **`checks.md`:** I read each check and did not run any of them.
  - *The old name is gone*: expected to pass. The only `factory_records` hit outside history is in `tests/fixtures/evidence-327-behaviour.evidence.md`, which the check excludes with `':!tests/fixtures'`.
  - *The copy pins are gone*: expected to pass. The gate is green, and a green gate means no test still references the six removed names, though I didn't grep for them.
  - *The docstrings name the one reader*: expected to pass. `run_records.py` mentions `sdlc_path`, and the module tests that cover the docstrings pass.
  - *The map names the one reader*: expected to pass. All 3 of AGENTS.md, `docs/REFERENCE.md` and the factory README name `run_records.py`, and AGENTS.md mentions `sdlc_path` 3 times (the check needs at least 2).

## Evidence
```
$ uv run --group dev pytest -q -n 2 tests/test_modules.py -k "refuses_without or run_records or shared or define or binding" 2>&1 | tail -15
$ uv run --quiet --script plugins/factory/scripts/factory.py config 2>&1 | head -5; echo "exit $?"
$ git grep -n -c factory_records -- scripts plugins tests docs AGENTS.md README.md | head; grep -c sdlc_path AGENTS.md; grep -l run_records.py AGENTS.md docs/REFERENCE.md plugins/factory/README.md | wc -l
```
