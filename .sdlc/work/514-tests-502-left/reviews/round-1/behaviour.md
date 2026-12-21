VERDICT: PASS

The change does what the spec says. The gate record is green, the board's page has no diff, and the new tests pass. I ran 8 tests for R1 to R4 and the whole of `tests/test_board.py`, with node v20.0.0 on this machine. I made no mutation runs of my own.

- R1 and R2: `cmd_seed_start()` now binds `sensitive = _sensitive(main, base)` once. It gives the same list to `seed_question()`, to `run_digest()` and to `seed_preview(..., sensitive=sensitive)`. `seed_preview()` takes `sensitive` as a keyword and passes it to `build_preview()`. The `docs_round` tests in `tests/test_factory_seed.py` pass.
- R3 and R4: the `session_prompt` tests in `tests/test_factory_docs.py` pass, along with the R1 and R2 tests above (8 passed in all).
- R5 to R9 and R11: the table in `notes.md` has 58 rows. It has 11 `kept: outside the harness` rows, and 4 `rewritten` rows each with a `kept part: outside the harness`. One unticked `- [ ]` line gives the 11 and 4 and points to the table. The full `tests/test_board.py` run gave 570 passed and 68 skipped. The skips are parametrized column and stage pairs at lines 1703 and 1706, not node skips.
- R10: the diff against the merge base has no change to `scripts/board.html`. The diff stat lists only `factory.py`, `tests/test_board.py`, `tests/test_factory_docs.py` and `tests/test_factory_seed.py`.
- Behaviour check: the spec names no command a person would run, so the closest path is the tests' own run of `cmd_seed_start` and `cmd_agent`. Both ran and behaved as the spec says.

## Notes

I read both `checks.md` sections and did not run them.
- **`## Every board page-text test has a verdict`: I expect it to exit 0.**
  - **Rows.** The table has 58 rows, each with one of the four verdicts and a non-empty detail. Every `rewritten` row has a `mutation:` with `→`, and `removed` names `test_rounds_are_labelled_b_and_landings_l`, whose pinning tests the row names.
  - **Checkbox line.** The one `- [ ]` line names `outside the harness` and no test.
  - **Not reread.** The 58 count and the node-marked runners I took from the table and the gate, and I did not reread them one by one.
- **`## The board's page is unchanged`: I expect it to exit 0.** The diff of `scripts/board.html` against the merge base is empty.
- **Gate record.** The round's gate (`./check.sh --round`, `Scope: round`) shows `GATE: PASS` in `build/round-1.gate.md`. I did not run the gate.
- **Refused calls.** Two of my calls came back exit 75 with "slots stayed short" and never ran. I reran each, and the reruns are the ones cited.

## Evidence

```
$ git merge-base HEAD main
$ git diff aab61523a9867ee139726d9a36cf616879f76683 --stat
$ git diff aab61523a9867ee139726d9a36cf616879f76683 --stat -- scripts/board.html
$ uv run --group dev pytest tests/test_factory_seed.py tests/test_factory_docs.py -q -n 2 -k "docs_round or session_prompt"
$ grep -c '^| `' .sdlc/work/514-tests-502-left/notes.md
$ git diff aab61523a9867ee139726d9a36cf616879f76683 -- plugins/factory/scripts/factory.py
$ uv run --group dev pytest tests/test_board.py -q -n 2
$ node --version
$ uv run --group dev pytest tests/test_board.py -q -n 2 -rs
```
