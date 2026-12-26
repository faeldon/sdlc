I built change 583 and left it uncommitted. The full gate passed on the remote runner (`factory.py check 583`, run 51880414476).

**What changed.** A change that `train --begin` leaves out now shows under Needs you on the board and in `status` at `test` and at `shipped`, whether or not the train's loop is running. Its need says why it was left out and what to do next, for example: `landing stopped at begin: left out of the train: couldn't be brought up to date on main: sdlc.py base refused: …: bring it up to date with /sdlc:ship NNN from its worktree or sdlc.py resolve; then /sdlc-factory:land NNN`. The need goes once a later landing records another step for the change.

**Slices built**
1. **Begin records the stop.** For each change it leaves out, `_train_begin()` now calls a new `_record_left_out()` (`train.py`). That writes the same `eject` record every other ejection writes, with `AFTER: begin` and one problem holding the reason and the way on. It also adds a `runs/ejections.jsonl` row with cause `refusal` and the train's start time. Nothing is committed, as the intent requires. `_record_land()` (`factory.py`) now takes an `after` value, because the step the old record names is from the earlier landing (555's was `recheck`). `run_records.BEGIN_AFTER = "begin"` holds the name.
2. **The need's wording.** In `needs_of()` (`sdlc.py`), begin's stop is now worded from its first problem, with commas turned into `;`. `status` joins a change's needs with commas, and an existing test forbids a comma inside a need. Every other stop keeps its current words.

The intent's open question, whether a second begin replaces the first stop: it replaces it, because each begin writes a fresh record.

**Tests and each requirement's broken run**
- **Begin records a stop with the reason and way on** (`test_land.py::test_a_change_left_out_at_begin_records_its_stop`). I turned the `_record_land` call off and the test failed on `stop is not None`. I then made `_record_land` ignore the `after` value and it failed on `'recheck' == 'begin'`. The test first gives the change an older `recheck` record, as 555 had; without that, ignoring `after` went unnoticed. It also checks that a begin that refuses outright records nothing.
- **An ejections row with cause `refusal`** (same test). I changed the cause to `"stop"` and it failed on the row comparison.
- **The need names why and the way on, with no comma** (`test_sdlc.py::test_a_stop_at_begin_names_its_way_on`). I made the begin check never match and the test went red; the board test below also went red, both stages. Removing the comma swap turned it red as well.
- **Under Needs you while the loop runs, gone after a later step, at both stages** (`test_board.py::test_a_change_left_out_at_begin_needs_you`). It went red on the same wording break above.
- Each piece of code was put back with Edit and the five named tests passed.
- Related groups also pass: `test_modules`, `test_train_lifecycle`, `test_stage_lifecycle` and `test_feature_map` (314 passed); the begin, behind and eject tests in `test_land.py` (9 passed); the stop, eject, need and train tests in `test_board.py` (108 passed, 5 skipped) and `test_sdlc.py` (41 passed).
- When I added my test I accidentally split `test_a_landing_stop_needs_the_person`; I put it back together.

**Status's Landing line.** I left it unchanged. The `rebase and ship again` mark is already dropped once a change has a need. For 555's case, whose branch tip is its landing commit, the line points at `/sdlc-factory:land`.

**plan.md** gained the comma rule and the docs it touches.

**notes.md** has two items left for later:
- For a merge conflict, the reason begin gets back already names a way on, so the stop repeats it. Once 580 lands, conflicts stay in the train and this goes away.
- The board's next step for a shipped stop still offers `/sdlc:close NNN by hand`, which won't work for a change that is behind main. The need itself names the right step.

**Docs.** `git grep -n -i "left out\b.*begin\|begin.*left out\|landing stopped at\|ejections.jsonl" -- README.md docs plugins/factory/README.md plugins/factory/skills` found the places that restate this. I updated `docs/REFERENCE.md` (the Needs you list) and `plugins/factory/README.md` (the far-behind paragraph and the `runs/ejections.jsonl` row), and updated `needs_of()`'s docstring.

- DECISION: [default] The record says `AFTER: begin`, not `train --begin` as the intent words it. Going ahead with `begin` unless told otherwise.
  - OPTION: `begin`: the existing `AFTER_RE` (`[a-z]+`) already reads it, so the record's shape doesn't change; the need reads `landing stopped at begin: …`
  - OPTION: `train --begin`: matches the intent's example, but every reader of `AFTER:` would need a wider pattern, including the pauses in `runs/step.md`
  - WHY: the intent says the `runs/land-step.md` shape is extended, never redefined
- DECISION: [default] Only begin's stop is worded from its problem; every other stop keeps `landing stopped at <step>`. Going ahead unless told otherwise.
  - OPTION: begin's stop only: other stops already have a step to fix and rerun, and the board shows their problems
  - OPTION: every stop that names a problem (the Approach's literal wording): every stop's need would get longer, and about ten existing board, status and lifecycle tests would change
  - WHY: other stops already name their step; begin's stop doesn't, so its need has to say why
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_land.py::test_a_change_left_out_at_begin_records_its_stop tests/test_sdlc.py::test_a_stop_at_begin_names_its_way_on tests/test_sdlc.py::test_a_landing_stop_needs_the_person tests/test_board.py::test_a_change_left_out_at_begin_needs_you
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 583
```
