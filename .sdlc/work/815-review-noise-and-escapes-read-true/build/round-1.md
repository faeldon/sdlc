I've built both halves of 815, and the full gate passed; the work is left uncommitted. Dropped findings in a trial round are now recorded by the arbiter's mark. The scorecard gets a second escape-rate row that dates each bug by the window its change closed in.

**Slice 1: a dropped finding's disposition** (`factory.py`, `agent_findings()`)
- A trial round's drop marks now set the disposition: `minor` stays `minor`, `spec` becomes `intentional`, and `false` or no mark stays `wrong`. A `same C<k>` drop takes whatever C<k> was given: `fixed` if it was kept, `recorded` while it's still carried, or the other drop's mark-based disposition. The reason stays the arbiter's.
- A round with no trial record is unchanged: every drop is still `wrong`.
- `read_verified()` needed no edit, because it already attaches the marks. The trial's own tally, the findings template and the disposition words are untouched.
- New test: `test_a_dropped_finding_is_recorded_by_its_mark`. I also updated `test_minor_and_spec_findings_reach_notes_and_never_rework`, which used to expect `wrong` for every drop. It now expects `recorded`, `minor` and `intentional`.

**Slice 2: the fair comparison** (`retro.py`, `bugs_retro()`)
- `rate.by_close` gains `previous_at_end`: the previous window's changes, counting only bugs reported before that window ended. `previous` keeps its meaning.
- Each by-way rate also gains an `older` count, which feeds the notes below.

**Slice 3: the scorecard**
- New Quality headline row `Escape rate, by closing window`, right after `Escape rate`. Its value is this window's by-close rate, its last is `previous_at_end`, and its trend is between the two (`unknown` under five changes). When the window before has since grown, its note says `the window before has come to X since`.
- `Escape rate` and both by-way rows keep their names, values, last values and trends. Their notes now start `by report date`, adding `; k of n from changes closed earlier` when there were escapes.
- The Autonomy question's bundle also gets the new row, so Quality, Autonomy and Tradeoffs each hold both rates.
- The sentence under the escapes table now compares this window with the one before as it stood when it ended. Where it differs, it adds what that window reads with every bug reported since.

**Tests added** (all in `tests/test_bugs.py`):
- `test_the_window_before_is_also_counted_as_it_stood_when_it_ended`
- `test_the_scorecard_dates_an_escape_by_its_change_s_closing_window`: late bugs read `up` by report date and `flat` by closing window.
- `test_each_way_s_escape_rate_notes_its_own_counts`
- `test_the_closing_window_row_reads_back_and_reaches_every_escape_bundle`

Several existing tests compared whole dicts or row lists. I updated them for the added key, row or note: the empty-bugs dict, the two `by_close` dicts, the two by-way dicts, the process-views escapes dict, `HOST_ROWS`, the null-note test, the pillar-only bundle test and the second-retrospective `last` loop. Each update only adds; no existing value changed.

**Each change broken and seen failing** (each put back with Edit, and green again):
- Mark lookup: mapping `spec` to `minor` turned C3 and C7 to `minor` instead of `intentional`, and the marks test failed.
- `same` join: flipping the join guard made both `same` drops `wrong`, and the marks test failed.
- Trial-only guard: removing it made the plain round give `intentional`, and the marks test failed.
- `previous_at_end` end bound: dropping it gave 2 escapes instead of 1, and `…as_it_stood…` failed.
- New row's last taken from `previous`: last became 0.4 and trend `down`, and `…dates_an_escape…` failed.
- Note's older count forced to 0: the note read `0 of 2` / `0 of 3`, and both note tests failed.
- Per-way `older` inverted: `unknown` became 0 instead of 2, and `…dates_an_escape…` failed.
- `INSIGHT_ROWS` emptied: the Autonomy bundle lacked the new row, and `…reaches_every_escape_bundle` failed.

**Docs:**
- `docs/REFERENCE.md`: the list of scorecard rows, a paragraph on how each escape row is dated, the insights bundle line, and `previous_at_end` and the sentence in the bugs paragraph.
- `plugins/factory/README.md`: the `findings.md` line now says what a trial drop is recorded as.
- Docstrings updated: `agent_findings`, `scorecard`, `_readings_text`, `insight_bundles`.

No `plan.md` and nothing in `notes.md`. No decisions raised, and every change has its test, so nothing is marked untestable. I wrote no `SKIP REVIEW` line: the diff changes what the retrospective and the findings record say, which is exactly what the behaviour review checks.

## Evidence

- `uv run --group dev pytest -q tests/test_trial.py`: 25 passed.
- `uv run --group dev pytest -q tests/test_bugs.py`: 127 passed.
- `uv run --group dev pytest -q -n 4 tests/test_retro.py tests/test_bugs.py tests/test_retro_hosts.py`: 646 passed.
- `uv run --group dev pytest -q tests/test_trial.py tests/test_factory_loop.py -k "dropped_finding_is_recorded or minor_and_spec or findings"`: 8 passed.
- Each broken run above was by name, with `-k`, and failed on its assertion as described. The new tests first failed on the missing behaviour: `KeyError: 'previous_at_end'`, the row missing after `Escape rate`, an empty note, and the Autonomy bundle lacking the row.
- `uv run --group dev ruff check` on the changed files: one E501 in `tests/test_retro.py`, fixed.
- `factory.py check 815`: passed, with plugin validation passed. A second call reported the code had already passed a check, so nothing ran.
- Docs search: `git grep -n` for `Escape rate`, `escape rate by way`, `scorecard rows (every row` and `by_close` across README.md, docs/, plugins/factory/README.md, guide/, skills/ and agents/, plus `wrong` in the factory README. Every hit is updated above.
