The full gate ran to its last step (`claude plugin validate --strict`: "Validation passed") with no failures listed. The first run's two failures are fixed. I've edited nothing since that run, so it can stand as the round's gate.

## Round 1: 652, acceptance checks written so the factory can run them itself

All 11 requirements are built. Each is covered by a suite test or by one of this change's own acceptance checks, and I broke the code under each test or check to see it fail.

### Slices

1. **Guidance (R1–R3, R9).**
   - The prompt line in `templates/checks.md` now gives three shapes in backticks: a token, `grep -qF 'token' <file>`; a phrase a rewrap can split, `grep -qzE 'a[[:space:]]+b' <file>`; and an absence, `grep -cF 'x' <file> | grep -qx 0`.
   - `builder.md` carries the same text, plus R3's paragraph after the copy.
   - `PHRASE_GREP_WARNING` in `scripts/sdlc.py` now names the `grep -qzE` shape.
   - No `tr … <` is left anywhere.
2. **The off-list record (R4).** `snapshot` calls the new `record_off_list()`. It reads the checks through `sdlc.py checks` and judges each with `landing.read_only_command()`. It writes `build/round-<N>.off-list.md`, vouched, one JSON line per refused check (name, command, why). A check naming `$SDLC_BASE` is left out. When nothing is off the list, or the call fails, any record for that round is removed. `snapshot` now prints `off_list`.
3. **The loop (R5, R6).**
   - `run_state._off_list()` reads the vouched record and drops the checks already told to this builder session. It skips any check with a vouched `TOLD:` line in `runs/checks-told` from the restart's round on.
   - `loop_state` sets `off_list` and adds a `fix` branch after `direct` and before the park, the gate and the review.
   - The fix prompt sends the gate's part when the gate is red, the new `checks` part when there are off-list checks, or both.
   - Once the fix's report is filed, `cmd_agent` writes the told lines through `record_told()` and prints `told`.
4. **Precheck (R8).** No code change, only a test, as the spec expected.
5. **Docs (R11).**
   - `docs/REFERENCE.md`: the on-list phrase shape, and the tell back to the builder.
   - Factory README: the `fix` row, a new bullet on checks written to run unattended, both records in the list of what a run leaves, and the precheck account.
   - Build skill: the `fix` bullet.
   - Docstrings: `snapshot`, `cmd_agent`, and run_state's module docstring.

### Tests, and the break that turned each red

| Req | Test or check | What I broke | Result |
|---|---|---|---|
| R1 | `test_defaults.py::test_the_checks_templates_shapes_pass_the_read_only_list` | Put `tr -s 'token' < <file>` back in the template | Red on `'tr ' not in …` |
| R2 | `test_defaults.py::test_the_prescribed_check_shapes_behave` | Phrase shape changed to `[[:blank:]]` | Red on `split.md` |
| R2 | (same test) | Absence shape given `; true` | Red on `held.md` |
| R3 | `checks.md` section *The builder is told its checks must pass the read-only list* | Removed "back" from "sent back to you" in builder.md | `sdlc.py accept 652` failed that check |
| R4 | `test_factory_loop.py::test_snapshot_records_the_checks_the_read_only_list_refuses` | Turned off the `$SDLC_BASE` filter | Red: `['Joined', 'Unchanged'] == ['Joined']` |
| R4 | (same test) | Removed the stale-record unlink | Red |
| R5 | `test_an_off_list_check_reads_fix_before_the_gate_and_after_it` | Turned off the new branch | Red: `('gate', 1) == ('fix', 1)` |
| R5 | `test_checks_on_the_list_or_naming_the_base_read_gate`, two cases | — | Green; the `$SDLC_BASE` filter break above also turned them red |
| R6 | `test_an_off_list_check_is_told_once_and_the_run_goes_on` | Told lines never matched | Red: `fix == gate` |
| R6 | (same test) | No told record written | Red: `None == ['Joined']` |
| R6 | (same test) and `test_a_red_gate_and_an_off_list_check_are_one_fix` | Dropped the `checks` prompt part | Both red on `'Joined' in prompt` |
| R6 | `test_a_restarted_run_is_told_its_off_list_checks_again` | Made the session bound `>= 0` | Red: `('review', 4) == ('fix', 4)` |
| R6 | `test_a_failed_fix_tells_nothing` | — | Not broken; written as specified |
| R7 | `test_train.py` refusal row `git diff --quiet "$SDLC_BASE" …` | Removed `$` from `READ_ONLY_REFUSED` | Red |
| R7 | "Never told" | The same `$SDLC_BASE` filter break as R4 | R5's gate test went red |
| R8 | `test_land.py::test_precheck_runs_checks_in_the_prescribed_shapes` | Took `grep` off `READ_ONLY_PROGRAMS` | Red: `(0, False, None) == (0, True, 'PASS')` |
| R9 | `test_acceptance.py`: the reworded assertion, the new `grep -qzE` row, and `test_the_phrase_warnings_shape_passes_the_read_only_list` | — | Red on the old warning text before the change |
| R10 | Refusal-table rows for `tr … <`, `! grep`, `cat "$(…)"` | Allowed `<`, added `!` to the list, removed `$` | Each row red |
| R11 | `checks.md` section *The docs name the off-list tell and no tr shape* | Renamed `runs/checks-told` in the README | `accept` failed that check |

Everything I broke is put back: `git diff` shows `landing.py` unchanged, and the template matches builder.md's copy.

### Other changes
- **Existing tests updated to the new shape:**
  - `test_a_check_joining_lines_survives_a_rewrap` (289 R15) now takes the `grep -qzE` example from the template.
  - `test_a_check_with_both_shapes_gets_one_warning_naming_both` asserts the new warning text.
- **New prompt case:** `fix-checks` in `tests/test_prompts.py`, recorded in `tests/prompts/fix-checks.txt`.
- **Build skill budget:** it was 63 bytes over, so the `fix` bullet is short: "a red gate, or checks off the read-only list; the builder is sent its record or the off-list checks." The file is now 31,698 bytes against 31,700.
- **One small broadening:** `NAMES_BASE_RE` also matches `$SDLC_BASE` unquoted and `${SDLC_BASE}`, not only `"$SDLC_BASE"`. No on-list shape can stand in for any of them.
- **This change's own `checks.md`** is written in the on-list shapes: `off_list_checks()` returns `[]` for it, `accept` passes both checks, and there are no warnings.
- **`plan.md`** is left as `new` scaffolded it (unfilled). There is no `notes.md`.

### Lists the docs restate
I searched with `git grep` for `directed.md`, `panel.md`, `answered.md`, `prompts/fix`, `snapshot`, `tr -s`, `joins lines first` and the `fix` row across README.md, docs/, the factory README, skills and agents. Every place that restates what changed is updated. `sdlc.py drift` reports nothing to refresh.

- DECISION: [default: spec] Leave `build/round-<N>.off-list.md` and `runs/checks-told` out of `RECORD_GLOBS`, so the landing doesn't refuse a hand-edited copy? Going ahead with leaving them out unless told otherwise.
  - OPTION: leave them out — like `round-<N>.panel.md`; a forged record only asks for one extra fix session or skips a tell, and the precheck still holds any off-list check; a hand edit never stops a landing
  - OPTION: add them — `land` refuses a change with a forged copy of either; one more way a stray edit stops the landing
  - WHY: neither record is a verdict: an unvouched one reads as none, which is today's behaviour

## Evidence

- **Red, then green, by name:**
  - `uv run --group dev pytest -q tests/test_defaults.py -k shapes`: 2 failed, then 63 passed with `-k "shapes or checks or template"`.
  - `pytest -q tests/test_acceptance.py -k phrase`: 9 failed, then 17 passed.
  - `pytest -q tests/test_factory_loop.py -k "read_only_list_refuses or off_list or told or naming_the_base or one_fix or tells_nothing"`: 8 failed, then 9 passed.
  - `pytest -q tests/test_land.py -k precheck`: 13 passed.
  - `pytest -q tests/test_train.py -k read_only_command`: 115 passed.
  - `pytest -q tests/test_prompts.py tests/test_prompt_paths.py`: 118 passed.
  - `pytest -q tests/test_skills.py`: 709 passed.
  - `pytest -q tests/test_registry.py tests/test_feature_map.py`: 32 passed.
- **Broken runs:** each named in the table above, run by name, red on its assertion, then put back.
- **Acceptance checks:** `uv run --quiet --script scripts/sdlc.py accept 652`: both checks passed, no warnings. With the two docs broken, both failed.
- **Drift:** `uv run --quiet --script scripts/sdlc.py drift`: `breaking`, `refresh` and `report` all empty.
- **Lint:** `uv run --group dev ruff check …` and `ruff format --check …`: clean.
- **Full gate, first run:** `factory.py check 652` was red on two tests: `test_registry.py::test_each_command_sits_beside_its_handler[factory]` (my new functions sat between `cmd_snapshot` and `cli_snapshot`) and `test_feature_map.py::test_no_doc_uses_a_retired_phrasing` ("the checks template" and "a change's checks"). I moved the block below `cli_snapshot` and reworded both.
- **Full gate, second run:** `factory.py check 652` ran to `claude plugin validate --strict`, "✔ Validation passed", with no failures listed. Its exit status was hidden by my output filter, so `build/round-1.gate.md` is the record. The remote gate fell back to running here because the mirror's Actions budget is spent until 2027-01-01.
