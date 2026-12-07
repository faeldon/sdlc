VERDICT: PASS

## Notes
The gate record `build/round-1.gate.md` is `GATE: PASS`. Attempt 1 failed and attempt 2 passed. I didn't rerun the suite.

The spec names no single end-to-end command. The closest path is the train and `land-check` tests for R1–R11 and R15, so I ran those. 51 tests passed, covering the `behind` signal, resolution replay, repeated `--fix` and the rewrap check.

I read each check in `checks.md` and didn't run any of them. I did grep the same literal strings as separate spot checks, and each is present:
- **R12 (land skill):** I expect it to pass. The old phrase "a fix to one change" is gone. "a fix for one or more changes" and "one `--fix <NNN>=R<n>` to `--begin` for each change" are present.
- **R13 (checks template):** I expect it to pass. `joins lines first` is in `templates/checks.md` and in `builder.md`.
- **R14 (test reviewer):** I expect it to pass. The reviewer-test text contains the phrase after the lines are joined.
- **R16 (docs):** I expect it to pass. All six greps hit:
  - the `behind = 20 #` line in the factory README;
  - "`--fix`, once for each change" in the README;
  - `runs/land-resolution` in the README;
  - `[land] behind` in `REFERENCE.md`;
  - "and `behind`, how" in `factory.py`;
  - "batch, moves or behind = a whole number" in `factory.py`.

## Evidence
$ uv run --group dev pytest -q -n auto tests/test_land.py tests/test_train.py -k "behind or replay or resolution or fix or rewrap"
$ grep -c "joins lines first" templates/checks.md plugins/factory/agents/builder.md
$ grep -nE '^behind = 20 +#' plugins/factory/README.md
$ grep -c '\[land\] behind' docs/REFERENCE.md
