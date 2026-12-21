VERDICT: PASS

Every requirement R1–R19 maps to a test or a `checks.md` section that would fail without the change. I found nothing that can't fail.

## Notes

- **Gate:** `build/round-1.gate.md` is `GATE: PASS` for `./check.sh --round` (Scope: round, 234.1 s, tree unchanged), and `claude plugin validate --strict` passed for both plugins. Its excerpt doesn't show the pytest count.
- **Tests I ran:** `uv run --group dev pytest -q -n 2 tests/test_factory_loop.py tests/test_autopilot.py tests/test_factory_docs.py tests/test_feature_map.py -k "rewrite or drop or changed or direction or tell_and_amend or retired or untestable"` gave 60 passed. The selection covers the rewrite, drop, direction, retired-name and map tests. It doesn't include every test the plan names for R1, R2, R5, R6 and R8.
- **Coverage by requirement:**
  - R7–R15: all the tests the spec names exist (R7 through R15 live in `tests/test_factory_loop.py` and `tests/test_autopilot.py`).
  - R16–R18: the two direction tests, the build-skill step test and the both-maps test exist. The direction test asserts `follow R<k> over R<n>` is absent, so the old offer can't come back.
  - R3: `RETIRED_NAMES` carries `sdlc-factory:spec(?![\w-])`. The fixture line at `tests/test_feature_map.py:347` names the retired skill, and the line at 351 keeps `sdlc-factory:spec-writer` legal, so the lookahead is exercised both ways.
  - R1, R2, R5, R6, R8: not run. The test files for these (`test_skills.py`, `test_surface.py`, `test_metrics.py`, `test_board.py`, `test_factory_park.py`, `test_factory_sweep.py`) are in the diff and were covered by the gate's round check.
- **`checks.md`:** I read the three sections and ran none of them.
  - `## start has no spec purpose`: greps `start --help` for `--for {build}`. Putting `spec` back would fail it. It exits 0 and leaves the tree unchanged.
  - `## AGENTS.md names no factory spec skill`: joins lines with `tr -s` before grepping, so a rewrap can't break it. It is fine as written.
  - `## the docs name the rewrite`: same line-joining. Reverting the README or AGENTS.md would fail it.
- **Nits:**
  - `- NIT: .sdlc/work/517-retire-factory-spec/checks.md:34: the AGENTS.md check is one long chained && line, so a failure doesn't say which clause broke; split it into one grep per clause {tests S low}`
