I built all of 299 in five slices, test first. It's uncommitted in the worktree. I reran every test I cite without a pipe this time, and they all pass. I made one call you should look at: the heat indicator now keeps each file's top 12 functions instead of 15 (decision below).

**1. Windows rules.** I replaced the one-file test with `test_every_script_is_a_windows_script`, which globs both script folders against `SCRIPTS`. It failed first, as intended, listing `autopilot.py`, `board.py`, `factory_records.py` and `run_state.py`. Once I listed them, all of `tests/test_windows.py` passed (139) with no fixes to the scripts.

**2. Heat indicator.** `test_heat_reads_every_factory_module` failed first for the same four factory modules, `evidence.py` and `parking.py` among them. I added all four to `FILES`, which goes beyond the Approach's two to meet the Outcome's "every factory module". With eight files at the old `TOP = 15`, the widest possible output is about 23k characters, over the retrospective's 20k `EVIDENCE_LIMIT`, and `test_this_repos_rows_stay_under_the_evidence_limit` went red. So I set `TOP = 12` (about 18.4k) and added a comment saying why. The heat and comment-health tests now pass (27).

**3. Control characters in a park record.** `test_a_park_s_control_characters_reach_no_reader` feeds an ESC, a BEL, a C1 CSI and a DEL into `RESOURCE:` and `HOLDER:`. It failed first with them passed through. Both `read_park()` copies now drop them with `CONTROL_RE`, and `factory_records.py` has its own copy of that regex, which the existing shared-name test pins to the factory's. The same record is in `PARK_RECORDS`, so the test that the two readers agree covers it. `test_modules.py` and `test_hand_gate.py` pass (166).

**4. Wording.** The `read_park()` and `capped_park()` docstrings in `factory_records.py` and the comment above `PARK_DEADLINE_DEFAULT` in `sdlc.py` now name `parking.py`. `AGENTS.md` now lists `shots` (`[ui] serve`, `[ui] shoot`) among the places the factory runs a host command. Two acceptance checks in `checks.md` cover this, and both pass.

**5. Refactors.** `specifying()` reads its three files through a local `text_of()`. `check_update()` and `_write_ci_cache()` both stamp their time with a new `_checked_now()`, which writes the same format as before. The update, CI-cache and board tests still pass (789 passed, 29 skipped across the eight touched test files).

- **`plan.md`:** I wrote it first, then updated it for the `TOP` change and for keeping `text_of()` local to `specifying()`.
- **`notes.md`:** two open items. Five more readers in `factory_records.py` could share a read-if-file helper. Park `- NOTE:` lines still keep control characters, though nothing in core shows them today.
- **Checks:** ruff format and check are clean, and `vet --strict` reports 0 problems.
- **Process slip:** I made one edit with BSD `sed -i ''` (a docstring line in `tests/test_function_heat.py`) before switching back to Edit. It left no stray file.

- DECISION: [default] Cut the heat indicator's per-file top from 15 to 12 so all eight files stay under the retrospective's 20k evidence limit? Going ahead with 12 unless told otherwise.
  - OPTION: TOP 12, all eight files — every factory module is in the heat indicator; each file shows 3 fewer functions, and the rows no longer match the last retrospective's top 15 one for one
  - OPTION: TOP 15, only `evidence.py` and `parking.py` added — the Approach's literal list and the same depth as before; `run_state.py` and `autopilot.py` stay out, against the Outcome
  - OPTION: raise `EVIDENCE_LIMIT` — keeps 15 everywhere; it changes a limit every host's `retro.evidence` uses, for one indicator in this repo
  - WHY: the Outcome asks for every factory module, and the limit is a host-facing constant this change shouldn't move
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_windows.py
$ uv run --group dev pytest -q tests/test_function_heat.py tests/test_comment_health.py
$ uv run --group dev pytest -q tests/test_modules.py tests/test_hand_gate.py
$ uv run --group dev pytest -q -n auto tests/test_windows.py tests/test_function_heat.py tests/test_comment_health.py tests/test_modules.py tests/test_hand_gate.py tests/test_update.py tests/test_base_ci.py tests/test_board.py
$ uv run --group dev ruff format --check scripts tests plugins .sdlc && uv run --group dev ruff check scripts tests plugins .sdlc
$ tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '`shots`, which starts the base branch'"'"'s `[ui] serve`'
$ grep -qF "A copy of \`parking.py\`'s \`read_park()\`" scripts/factory_records.py && grep -qF "A copy of \`parking.py\`'s \`capped_park()\`" scripts/factory_records.py && grep -qF "as \`parking.py\`'s \`_park()\` takes" scripts/sdlc.py && ! grep -qF "\`factory.py\`'s \`read_park()\`" scripts/factory_records.py
$ uv run --quiet --script scripts/sdlc.py vet --strict

I fixed the round 1 red gate. It failed on one test, `tests/test_feature_map.py::test_agents_md_fits_100_columns`: the `shots` sentence I added to `AGENTS.md` left a 125-column line; nothing else failed (4886 passed). I reran only the affected tests, not the full suite.

**Fix:** my addition now wraps inside 100 columns and ends on the original line break (`…is the` / `one place it commits,`). The rest of the paragraph is back to its original lines, and the diff to `AGENTS.md` is now only the inserted sentence.

I first tried rewrapping the lines after it instead. Each rewrap just pushed the long line further down, and those intermediate runs of the column test failed. I undid all of that rewrapping.

`test_feature_map.py` and `test_modules.py` now pass (106), and the `AGENTS.md` acceptance check in `checks.md` still passes. No other code changed this round, so the round 1 report, its `TOP = 12` decision and `notes.md` all still apply.

## Evidence

$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py
$ tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '`shots`, which starts the base branch'"'"'s `[ui] serve`'
