VERDICT: PASS

I found no failures. The end-to-end path is the factory's gate count and the landing's untracked-path reads. The spec names no command for it, so I ran the tests that exercise it.

## Notes
- The gate record `build/round-1.gate.md` is `GATE: PASS` for `./check.sh --round`, with scope `round`. I did not rerun the gate.
- I ran the new tests and the suites the spec's Verification names. They all pass: 426 tests, including `test_one_reader_lists_the_untracked_paths_outside_a_change` (R1), `test_the_gate_counts_untracked_paths_as_the_landing_reads_them` (R2), `tests/test_modules.py` (R4 and R9) and the park and decision suites (R5 and R6).
- I did not run `tests/test_train.py` or the existing `tests/test_land.py` tests R3 cites. The gate record covers them.
- The first grep exited 75 because the machine's slots stayed short, so it never ran. I ran it again and it did.
- Reading the source, I found these:
  - `landing.untracked_outside`, `landing.decision_shown`, `landing.conflicts_resolved` and `factory._main_terms` exist.
  - `landing.py` defines `untracked_outside`, so `factory.py` doesn't.
  - `run_records.py` still defines `capped_park`, `shown_items`, `resolved_files` and `_terms`. That is the intended single definition.
  - No `_unseen_paths`, `_all_untracked_outside` or `_untracked_outside` remains in `plugins`, `scripts`, `docs`, `AGENTS.md` or `README.md`.
- `checks.md`, read and not run:
  - **`## The copied readers are gone`:** I expect it to exit 0. Nothing in `plugins/factory/scripts` matches its pattern. The only `def` hits are in `scripts/run_records.py`, outside the folder it searches.
  - **`## No doc names a removed reader`:** I expect it to exit 0. My own grep of the same names, plus `parking.capped_park` and `landing.(shown_items|resolved_files)(`, found nothing in the docs, plugins or scripts. I did not search for its `` `factory.py`'s `_terms(` `` form separately.

## Evidence
```
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_land.py::test_one_reader_lists_the_untracked_paths_outside_a_change tests/test_factory_gate.py::test_the_gate_counts_untracked_paths_as_the_landing_reads_them tests/test_modules.py tests/test_factory_park.py tests/test_factory_decisions.py 2>&1 | tail -8
$ grep -rnE '_unseen_paths|_all_untracked_outside|_untracked_outside|^def (capped_park|shown_items|resolved_files|_terms)\(|parking\.capped_park|landing\.(shown_items|resolved_files)\(' plugins scripts docs AGENTS.md README.md | head; grep -rn "def untracked_outside\|def decision_shown\|def conflicts_resolved\|def _main_terms" plugins scripts
```
