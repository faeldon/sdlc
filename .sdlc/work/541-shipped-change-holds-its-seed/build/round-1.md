A seed whose change has shipped but not closed now reads as `building`, so `status`, `status --json` and the board no longer offer it for a second change. This was a Tier 1 build in one slice. I wrote a short `plan.md` because the Approach touches several files.

**What changed**
- **One list:** `analyze()` returns `holding` beside `open`, every change whose stage isn't `dropped`. `status`, `status --json` and the board's `register()` all pass it to `next_up()`, whose docstring now says a shipped change holds its seeds until close. `open` keeps its meaning.
- **Docs:** `docs/REFERENCE.md` and `guide/process.md` say a seed is held until close. I re-recorded `.sdlc/setup.json` because `guide/` changed.
- **AGENTS.md:** no edit.

**Tests and their broken runs**
- **Shipped change holds its seeds** (`test_a_shipped_change_holds_its_seeds_until_close`): went red with shipped changes left out of `holding`. It also went red with only the text report, and then only `--json`, put back on `open`.
- **Dropped change frees its seed** (`test_a_dropped_change_frees_its_seed`): went red with dropped changes let into `holding`.
- **The board agrees** (`test_the_register_leaves_out_a_shipped_changes_seed`): went red with `register()` put back on `open`.

Everything is restored, and the named tests pass (420). Two existing tests now compare against `holding`, the list `status` passes. I didn't run the full suite.

**Left in `notes.md`:** the `■ Bugs` count still reads `open`, so a bug fixed by a shipped change counts as open until its close.

- FINDING: The Outcome says a seed that comes after a shipped change's seed "stays `waiting` … as it would for an open change", but behind an open change such a seed reads `ready`, with that change's number in `depends_on` (since 294). The two halves of that line can't both hold.
- FINDING: The Approach says `next_up()`'s `live` set frees a dropped change's seed even if one is passed by mistake. It does so only for `After:` seeds and nits: the seed itself would read `building`. No caller passes a dropped change, so I left it as it is.
- DECISION: [default: spec] Should a seed that comes after a shipped change's seed read `ready` with a wait on that change, as behind an open change? Going ahead with that unless told otherwise.
  - OPTION: `ready`, with the shipped change in `depends_on` — the same rule for open and shipped, and the new change can be held until the first one closes; the seed is listed before that close
  - OPTION: `waiting` until the `Close` commit — follows the Outcome's words; needs a separate rule for shipped changes, and the seed would go from `ready` back to `waiting` when the first change ships
  - WHY: the Outcome's first line says a shipped change holds seeds "exactly as an open change does"

## Evidence

```
$ uv run --group dev pytest -q tests/test_sdlc.py::test_a_shipped_change_holds_its_seeds_until_close tests/test_sdlc.py::test_a_dropped_change_frees_its_seed tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed tests/test_board.py::test_the_register_is_status_s_ranking tests/test_next_up.py tests/test_stage_lifecycle.py tests/test_defaults.py tests/test_modules.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ git grep -n 'next_up(.*a\["' -- scripts
```
