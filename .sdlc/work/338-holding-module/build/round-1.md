The move is built, but one test is red, `test_this_repos_rows_stay_under_the_evidence_limit`, and fixing it is your decision, so I've stopped. Adding `holding.py` to the heat indicator's file list makes its widest output 20,866 characters, over the retrospective's 20,000 limit. The spec foresaw this and told me not to change `TOP` or the limit myself. Everything else I ran passes. Nothing is committed.

**What was built**
- **The tests first:** I added the holding entries and the new tests to `tests/test_modules.py` and the new path to the Windows and heat file lists. I ran them before the move: 10 failed because `holding.py` didn't exist yet.
- **The move:** a one-off script outside the repo cut the 29 functions of R1 out of `factory.py` into the new `plugins/factory/scripts/holding.py`. Each name that stays in `factory.py` is now read as `factory.<name>`, and the seven callers left in `factory.py` call `holding.<name>`. Only line wrapping changed in the moved code; no logic did.
    - `holding.py` defines no constants: every constant stays in `factory.py`, in place.
    - `factory.py` loads it by path, like `parking.py`, and `import keyword` is gone.
    - Its docstring is the hold's contract (R8).
- **`landing.py`:** only `released_by()` changed, its five reads now going through `factory.holding`.
- **Tests:** `git mv tests/test_factory.py tests/test_holding.py`. There, and in `test_factory_seed.py`, `test_land.py` and `test_modules.py`, the only edits are moved names reached as `factory.holding.<name>` (plus the `_pause` stand-in and some line wrapping). No assertion changed.
- **Docs:** `AGENTS.md` and the factory README now name `holding.py`.

**Tests added, and what they prove**
- R1 and R6: `test_the_named_code_lives_in_its_module[holding]` and `test_the_hold_lives_in_holding`, which also checks the rename.
- R2: `test_the_line_between_script_and_module_holds[holding]`, with `holding.py` listed beside every other factory module.
- R3: `test_the_hold_command_stays_a_factory_command`.
- R4: `test_holding_defines_no_constant` and `test_the_hold_records_names_stay_pinned`.
- R5: `holding` added to the load-by-path, live-binding, nothing-at-load, never-loads-`sdlc.py` and `FACTORY_SCRIPTS` checks.
- R8: `test_the_holding_docstring_holds_the_rules`.
- R9: `test_the_docs_point_to_the_holding_module`.

**Runs**
- The hold, modules, seed, land and Windows test files: 713 passed.
- `test_heat_reads_every_factory_module`: passed.
- `ruff check` and `ruff format --check` on the whole repo: clean.
- `test_this_repos_rows_stay_under_the_evidence_limit`: failed, as above. I measured the output at `TOP` 11: 19,156, under the limit.
- I haven't run the full gate.

`factory.py` went from 10,802 lines to 10,044, and `holding.py` is 844. `plan.md` was written before the code and still matches what was built. `notes.md` has the line counts and one unticked item: `factory.py` defines `SINCE_RE` and `FENCE_RE` twice each, left alone as the spec says.

- DECISION: [blocking] With `holding.py` in `.sdlc/function-heat.py`'s `FILES`, the heat output at its widest is 20,866 characters, over `retro.EVIDENCE_LIMIT` (20,000). Lower `TOP` from 12 to 11? Recommend lowering `TOP` to 11.
  - OPTION: lower `TOP` to 11 — 19,156 characters at the widest, under the limit; each file shows 11 functions instead of 12
  - OPTION: raise `EVIDENCE_LIMIT` in `scripts/retro.py` — every file keeps 12 functions; it changes what core's retrospective accepts from every indicator, for one file of this repo
  - OPTION: leave `holding.py` out of `FILES` — no limit moves; `test_heat_reads_every_factory_module` fails, and R10 is unmet
  - WHY: the spec's boundary puts both `TOP` and the limit with the person; `TOP` is this repo's own indicator setting, and the limit is core's
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_holding.py tests/test_modules.py tests/test_factory_seed.py tests/test_land.py tests/test_windows.py
$ uv run --group dev pytest -q tests/test_function_heat.py::test_heat_reads_every_factory_module
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .

I lowered `TOP` from 12 to 11 in `.sdlc/function-heat.py`, as D1 decided, and the full gate is now green. Nothing is committed.

- **The fix:** with `TOP` at 11, the heat output fits under `retro.EVIDENCE_LIMIT` with `holding.py` in its file list. No test pins the value itself.
- **Plan:** `plan.md`'s line for `.sdlc/function-heat.py` now records the `TOP` change and why.
- **Tests:** all 9 in `tests/test_function_heat.py` pass, `test_this_repos_rows_stay_under_the_evidence_limit` included. That was the one test still failing last round.
- **Full gate:** `factory.py check 338` passed: ruff check, the format check, the suite (5,500 passed, 55 skipped) and `claude plugin validate --strict` for both plugins. The validator warned that neither plugin has an icon; that doesn't change its result.
- **Notes:** `notes.md` has the line counts and one open item: `factory.py` defines `SINCE_RE` and `FENCE_RE` twice each, left as they are because the spec rules out fixing them here.

No new decisions this round.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_function_heat.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 338
