I've built all five slices of 240, so each Tier 2 change's `Close` commit now gets an `Sdlc-Spec` line, and the retrospective reports spec figures by tier, size and model. The tests named in R1–R11 pass and ruff is clean. My one full gate run had one failure, which I fixed. The script's gate hasn't run since that fix.

**Slices built**
1. **The copies and the reader** (R1, R3): `factory_records.py` now holds `REVISION_RE`, `RESTART_RE` and `reconsider_section()`, copied from `factory.py` and pinned, and a new `spec_counts(show, listing)`.
2. **The line** (R2, R4, R6, R7): `metrics.requirements()` and `metrics.spec_line()`. `parse_trailers()` reads the line back as `spec` with no change. The metrics docstring has the `Sdlc-Spec` paragraph and now says `spec_edits` counts only what the transcripts show.
3. **Close writes it** (R5): a new `_spec_trailer()` in `closing.py`, called from `finish()` after the runtime line. A Tier 1 or dropped change gets no line. If building it raises, the line is left out, coverage gains ` spec=failed`, and close still lands.
4. **The retrospective** (R8–R10): `spec_view()` reads each change's `Sdlc-Spec`, or works the figures out from its own commit, and lists a change with no `spec.md` under `missing_because`. It groups by tier, requirement band and model, and gives `where`. Per-change rows appear only with `--metrics`. The report's Quality section has a *Specs* paragraph.
5. **Docs** (R11): REFERENCE.md (*Metrics*, *Retrospectives*), FEATURES.md (`Sdlc-Spec`) and the `factory_records.py` docstring.

**Tests added**
- `test_reconsider_section_is_the_factorys` (3 cases), and `RECORD_NAMES` gains the four new names (R1).
- `test_spec_counts_reads_a_runs_records` (R3).
- `test_requirements_are_read_from_their_section_alone` (R2).
- `test_spec_line_counts_what_failed`: the host's case with 19 requirements, plus a hand spec and ids that must not count as cited (R4).
- `test_the_spec_line_holds_no_text` (R6).
- `test_spec_line_round_trips` and `test_the_spec_line_leaves_rework_alone` (R7).
- `test_close_writes_the_spec_line`: Tier 2 gets the line after `Sdlc-Runtime`; Tier 1 and dropped don't. I removed the dropped check for a moment and the test failed (R5).
- `test_a_spec_line_that_fails_never_stops_close` (R5).
- `test_history_gives_what_close_would_have`: figures from history equal what `measure_change` writes (R8).
- `test_spec_figures_by_group` (R9) and `test_the_report_shows_spec_figures` (R10).

**Existing tests changed**
- `test_retro_prints_each_change_s_numbers_only_when_asked` now also pops `spec.changes`, as it does for the other per-change rows.
- R6's fixture first used paths shaped like a home directory, which `test_nothing_local` forbids. That was the full gate's one failure (4215 passed). I swapped in neutral paths, and both tests pass.

**Run on this repo's history** (read-only)
- `retro` and `retro --report` both exited 0. The window since the last retrospective holds 2 Tier 2 changes, both opus, neither failed, and the *Specs* paragraph renders under Quality.
- Over all of history: 117 Tier 2 changes, all read from history and none missing. 78 had an opus spec-writer and 39 a hand spec. 12 were revised at the yes, 3 failed in the build and 3 drifted after it, including 222's 15 lines (R2, R18), the intent's case.

**plan.md**: written before the code. Two updates since: closing's step became its own function, because inline it took `measure_change` over the 100-line limit; and the lean-output test change is listed.

**notes.md**: one open item. A spec written with `/sdlc:spec` still has no drift; a hash of `spec.md` recorded when design ends would give it one.

- DECISION: [default] A Tier 2 change whose records raise while being read from history goes under `missing_because` as `unreadable`. Going ahead with that unless told otherwise.
  - OPTION: `unreadable` — never a 0, and the cause shows in the coverage line; one more reason word than the spec names
  - OPTION: leave it out silently — matches the spec's text exactly; the coverage line then doesn't add up to the window
  - WHY: R8 says never a 0 for a change it can't read, and R10's coverage line must say why the rest are missing
- DECISION: [default] Add `spec` to the Quality insight bundle, so the retrospective's insight agent sees the figures. Going ahead unless told otherwise.
  - OPTION: add it — the Quality synthesis can talk about where specs fail; one more key in its bundle
  - OPTION: leave it out — exactly the spec's scope; the agent never sees the new figures
  - WHY: the intent's outcome is a retrospective that can say where specs fail, and the insight answers are how it says so

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_modules.py -k "reconsider_section or live_in_factory_records or shared_name"
4 failed, 1 passed, 48 deselected in 0.14s
exit: 1

$ uv run --group dev pytest -q tests/test_retro.py -k spec_counts
1 failed, 291 deselected in 1.37s
exit: 1

$ uv run --group dev pytest -q tests/test_retro.py tests/test_modules.py -k "spec_counts or reconsider_section or live_in_factory_records or shared_name or named_outside"
7 passed, 338 deselected in 0.84s
exit: 0

$ uv run --group dev pytest -q tests/test_metrics.py -k "spec"
4 failed, 3 passed, 206 deselected in 0.30s
exit: 1

$ uv run --group dev pytest -q tests/test_metrics.py -k "spec or requirements"
8 passed, 205 deselected in 0.16s
exit: 0

$ uv run --group dev pytest -q tests/test_archive.py -k "spec_line"
2 failed, 176 deselected in 2.46s
exit: 1

$ uv run --group dev pytest -q tests/test_archive.py -k "spec_line or runtime"
4 passed, 174 deselected in 5.20s
exit: 0

$ uv run --group dev pytest -q tests/test_archive.py -k "close_writes_the_spec_line"   (with the dropped guard removed)
E       AssertionError: a dropped change
1 failed, 177 deselected in 2.52s
exit: 1

$ uv run --group dev pytest -q tests/test_retro.py -k "history_gives or spec_figures"
3 failed, 292 deselected in 42.07s
exit: 1

$ uv run --group dev pytest -q tests/test_retro.py -k "history_gives or spec_figures or spec_counts"
4 passed, 291 deselected in 19.54s
exit: 0

$ uv run --group dev pytest -q -n auto tests/test_metrics.py tests/test_modules.py tests/test_archive.py tests/test_retro.py tests/test_feature_map.py
FAILED tests/test_modules.py::test_close_is_a_sequence_of_named_steps - Asser...
FAILED tests/test_retro.py::test_retro_prints_each_change_s_numbers_only_when_asked
FAILED tests/test_feature_map.py::test_every_fixed_term_has_an_entry - Assert...
3 failed, 746 passed in 89.83s (0:01:29)
exit: 1

$ uv run --group dev pytest -q -n auto tests/test_modules.py tests/test_retro.py::test_retro_prints_each_change_s_numbers_only_when_asked tests/test_archive.py -k "named_steps or numbers_only or spec_line or runtime"
6 passed in 12.51s
exit: 0

$ uv run --group dev pytest -q -n auto tests/test_feature_map.py tests/test_metrics.py
223 passed in 0.89s
exit: 0

$ uv run --quiet --script scripts/sdlc.py retro --metrics > /tmp/240-retro.json
{'n': 2, 'from_history': 2, 'missing_because': {}, 'where': {'at_yes': 0, 'in_build': 0, 'after_yes': 0, 'n': 2}}
exit: 0

$ uv run --group dev python /tmp/240-allhist.py
{'n': 117, 'from_history': 117, 'missing_because': {}, 'where': {'at_yes': 12, 'in_build': 3, 'after_yes': 3, 'n': 117}}
models: {'hand': 39, 'opus': 78}
drifted: [('149-landing-resolver-agent', 'opus', 6, 'R14'), ('180-workarounds-tagged', 'opus', 2, None), ('222-parked-changes', 'opus', 15, 'R2,R18')]
exit: 0

$ uv run --quiet --script scripts/sdlc.py retro --report > /tmp/240-report.md
Specs: 2 Tier 2 changes, 2 of them from history; 0 missing.
- Where they failed: at the yes 0, in the build 0, after the yes 0, of 2.
| Model | Changes | Revised | Drifted | Median drift | Untestable | Escalated | Restarted |
| opus | 2 | 0 (2) | 0 (2) | 0 (2) | 0 (2) | 0 (2) | 0 (2) |
exit: 0

$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 240
FAILED tests/test_nothing_local.py::test_nothing_in_the_repo_is_forbidden - a...
1 failed, 4215 passed, 29 skipped in 250.31s (0:04:10)
exit: 1

$ uv run --group dev pytest -q tests/test_nothing_local.py tests/test_metrics.py -k "forbidden or spec_line_holds_no_text"
2 passed, 219 deselected in 0.77s
exit: 0

$ uv run --group dev pytest -q -n auto tests/test_metrics.py tests/test_modules.py tests/test_archive.py tests/test_retro.py tests/test_feature_map.py tests/test_nothing_local.py -k "spec or requirements or reconsider_section or shared_name or live_in_factory_records or named_outside or named_steps or numbers_only_when_asked or fixed_term or forbidden or runtime"
45 passed in 23.85s
exit: 0

$ uv run --group dev ruff check .
All checks passed!
exit: 0

$ uv run --group dev ruff format --check .
350 files already formatted
exit: 0

$ cat .sdlc/work/240-spec-failure-metrics/notes.md
- [ ] A spec written with `/sdlc:spec` still has no drift: recording a hash of `spec.md` when design
exit: 0
