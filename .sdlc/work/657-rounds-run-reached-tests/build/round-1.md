# Round 1: change 657 is built, and a round now runs only the tests its changed paths reach

All 15 requirements are built, uncommitted. Each requirement's test went red on its assertion when I broke the code it covers, and green again once restored. Two exceptions, both explained under the break runs: R4's `--static` case can't go red, and R3's "no map" and "bad JSON" cases error rather than fail an assertion. I didn't work test-first: I wrote `impact_gate.py`, the conftest wiring and the builder before their tests, so the break runs are the only proof each test can fail.

## What was built

- **The reader, `tests/impact_gate.py` (new).** It uses the standard library and `tests/` only. It holds the constants and functions the spec's Design names: `MAP_FILE`, `MAP_ENV`, `MAX_AGE` (2 days), `WHOLE_DIRS` (20), `REACHES_ALL`, `ALWAYS_FILES`, `load`, `usable`, `cut`, `narrow`. I added three small helpers: `ruling` (the map a round narrows by, or why not), `where` (where the map is found) and `shares` (how much of each file the map keeps).
- **`tests/conftest.py`.**
  - Only the `--round` branch narrows, after `round_gate.deselect()`; `--rest`, `--failed`, `--static` and a plain run are untouched.
  - R6's rule: a round the map cut to nothing exits 0. Under xdist the controller collects nothing, so each worker passes the flag back through `workeroutput`; an experiment confirmed this works.
  - R5's session fixture sets `SDLC_IMPACT_MAP` to empty for every test.
- **The builder, `tests/impact_map.py` (new).** It clones the main checkout at the base branch's tip, runs the suite with coverage contexts and an audit hook, and writes the map into the git common dir through a temp file. A red suite or any earlier failure writes nothing. The same file does three jobs: the build command; copied into a temp folder as `sitecustomize.py`, the audit hook in every Python process; and, loaded with `-p sitecustomize`, the pytest plugin. That keeps all of it real, linted code rather than code in a string. `loads()` moved here from `test_round_gate.py`, which now imports it.
- **`tests/remote_gate.py`.**
  - `carry_impact()` runs in round mode only, and adds one file holding the map and the full changed list to the temp index.
  - `carried()` reads that file back on the runner.
  - `shard_command()` gives pytest the map's path and the full changed list, or an empty `SDLC_IMPACT_MAP` when there is no carry.
  - `split()` takes a new `shares` argument, and `shard()` prints no time line for a file the map cut any test of.
- **Docs (R15).** `check.sh`'s header, the docstrings of `round_gate.py` and `remote_gate.py`, the `round_check` comment in `.sdlc/config.toml`, and both sections of `docs/CONTRIBUTING.md`. `.sdlc/SDLC.md` also restates what a round leaves out, so it got a line too.
- **`checks.md`.** Two acceptance checks: *Nothing builds the map and nothing is added* (R14) and *The docs name the map* (R15).
- `plan.md` stays the unfilled scaffold, `notes.md` has nothing in it, and there are no rework items in this round.

## Tests added

In `tests/test_impact_gate.py` (new), one or more per requirement:

| Req | Test | What it proves |
|---|---|---|
| R1 | `test_a_round_keeps_only_the_tests_the_changed_paths_reach` | Stand-in items, then a child `pytest --co --round` on a fixture map |
| R2 | `test_tests_the_map_cannot_place_always_run` (4 cases) | Unmapped, static, shape-file and `whole` tests always kept |
| R2, R3 | `test_every_always_file_and_reaching_path_exists` | No listed path has gone missing |
| R3 | `test_nothing_narrows_when` (22 cases, scratch repo) | Each fallback gives no map, with a control case that does narrow |
| R3 | `test_every_gate_module_reaches_all` | Every `tests/` module the gate imports is in `REACHES_ALL` |
| R4 | `test_only_a_round_reads_the_map` (plain, failed, static, rest) | Each mode collects the same with or without a map |
| R5 | `test_a_test_sees_no_map` | The variable is empty inside a test |
| R6 | `test_a_round_narrowed_to_nothing_passes` (one process, xdist) | Exit 0 when the map emptied the round; exit 5 otherwise |
| R7 | `test_the_builder_assembles_the_map`, `test_a_red_build_writes_nothing` | The build, from stand-in logs, without the coverage package |
| R8 | `test_import_time_reads_reach_every_importer`, `test_a_pycache_read_is_its_source` | A real child run of the hook |
| R9 | `test_a_root_listing_flags_whole` | A real child run of the hook |
| R13 | `test_no_land_rest_while_rounds_narrow` | This repo's config sets no `land_rest` |

In `tests/test_remote_gate.py`:

| Req | Test |
|---|---|
| R10 | `test_the_scratch_commit_carries_the_impact_only_in_round_mode`, `test_a_failed_impact_carry_leaves_the_tree_as_added` (2 cases) |
| R11 | `test_a_shard_narrows_as_the_local_round_does`, `test_split_weighs_the_kept_tests_and_keeps_the_browser_pin` |
| R12 | `test_a_narrowed_file_reports_no_time` |

## Break runs (each test red on its assertion, then restored with Edit and green)

- **R1:** flipping `cut()`'s reach check turned R1 red. Swapping `_narrow()` in the conftest for no narrowing turned R1's child run and R11 red.
- **R2:** removing `cut()`'s `whole`, `ALWAYS_FILES` and `STATIC` guards turned those three cases red. Making `narrow()` also drop tests the map lacks turned `[unmapped]` red.
- **R3:**
  - `usable()` returning early after the `SDLC_CHANGED` check turned 17 cases red: ancestry, fork, the three time cases, unknown path, and all 11 `REACHES_ALL` paths.
  - `load()` skipping its shape check, plus `ruling()` reading an unset `SDLC_CHANGED` as empty, turned the wrong-version, malformed and unset cases red.
  - Removing `tests/static_gate.py` from `REACHES_ALL` turned `test_every_gate_module_reaches_all` red, naming it.
  - "No map" and "bad JSON" have no break that gives a wrong answer: removing `load()`'s `except` makes the test error rather than fail an assertion.
- **R4:** narrowing in the `--rest` branch turned `[rest]` red. Narrowing at the top of the hook turned plain, failed and rest red. `[static]` can't go red: every id it keeps is a static test, which R2 never narrows.
- **R5:** deleting the variable instead of setting it empty turned the test red.
- **R6:**
  - dropping the xdist hand-off turned `[xdist]` red (`assert 5 == 0`);
  - inverting the emptied condition turned both cases red;
  - letting every empty `--round` pass turned the pair red (`assert 0 == 5`).
- **R7:** ignoring a red suite turned the red-build test red, and dropping the import closures from `assemble()` turned the builder test red.
- **R8:** dropping closures, removing the `__pycache__` mapping (`dyn_helper.py` was lost) and removing the collection owner (the module's reads were lost) each turned it red.
- **R9:** removing the root check turned `test_root` red. Removing the import-listing filter flagged `test_lazy` `whole`; that only showed once I made `test_lazy` call `importlib.invalidate_caches()`, since before that the import system's directory caches were already full.
- **R10:** carrying in every mode turned the `full` case red, and removing the call turned the round case red. Removing the carry's `except` turned both failure cases red (exit 75).
- **R11:** `split()` ignoring `shares` turned the split test red.
- **R12:** dropping the no-time rule for cut files turned R12 red.
- **R13:** adding `land_rest` to the config turned it red.
- **R14, R15:** these are proved by the `checks.md` sections, which both pass when run by hand. A sanity run showed each pattern catches what it should, and that the base's `round_gate.py` fails R15's grep.

## Docs that restate the gate

I searched `README.md`, `docs`, `AGENTS.md`, `.sdlc/*.md` and the factory README with `git grep -n -E "round_gate|remote_gate_times|land_rest|--rest\b|loads\("`. Only `.sdlc/SDLC.md` restated what a round leaves out; it is updated. The `land_rest` lines in `docs/REFERENCE.md` and the factory README describe the host contract, which this change doesn't touch.

- DECISION: [default: spec] Weigh a narrowed file in `split()` as today's weight times the share of its map-held tests' seconds the map keeps, rather than the map's raw kept seconds? Going ahead with the share unless told otherwise.
  - OPTION: share × today's weight — the map's seconds are this machine's while the kept times are the runner's, and with no times kept the weight is bytes, so raw map seconds would mix units and skew the split; cut entirely still weighs nothing and an unmapped file still keeps its weight
  - OPTION: the map's kept seconds, as R11 words it — literal; mixes local seconds with runner seconds or bytes
  - WHY: the split balances only when every file is weighed in one unit
- DECISION: [default: spec] Credit a test that listed a directory with the files directly in it, beyond R9's `whole` flag? Going ahead with crediting unless told otherwise.
  - OPTION: credit them — deleting a file reaches a test that only listed its folder (a count or a "has every file" test); costs a little narrowing
  - OPTION: listings only flag `whole` — narrows more; a deletion can skip a test whose listing it changes
  - WHY: content edits can't change a listing, but deletions can, and a deleted path is one the map knows
- DECISION: [default: spec] Ignore the import system's own directory listings in the hook? Going ahead with ignoring them unless told otherwise.
  - OPTION: ignore listings made from `<frozen importlib…>` — imports list every `sys.path` folder, the root included under `python -m`, which would flag tests `whole` and credit all of `scripts/` to every test that starts a child
  - OPTION: record every listing — simpler; much of the saving is lost
  - WHY: R9's `test_lazy` goes `whole` without the filter
- UNTESTABLE: none
- PERSON: build a real map, `uv run --group dev --with coverage python tests/impact_map.py build`, and check its last line names the base commit, about 11,000 tests, the share with reads in a child and the number flagged `whole`, then run the spec's local narrowed round (`SDLC_CHANGED=README.md SDLC_FORK=$(git merge-base main HEAD) ./check.sh --round`, and again with `SDLC_IMPACT_MAP=` set and with `SDLC_CHANGED=tests/conftest.py`), the maintainer
- PERSON: run one remote round against the mirror (`./check.sh --round --remote`) and check each shard's pytest line shows deselected tests and the billed minutes fall toward 21 a run, the maintainer

## Evidence

- `uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_impact_gate.py tests/test_round_gate.py tests/test_remote_gate.py tests/test_static_gate.py tests/test_windows.py tests/test_nothing_local.py tests/test_defaults.py`: 787 passed in 158 s.
- After the last edit, `uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_impact_gate.py tests/test_remote_gate.py -k "impact or narrow or split or carries or shard or test_impact_gate"`: 61 passed.
- `uv run --quiet --group dev ruff check .`: all checks passed. `uv run --quiet --group dev ruff format --check .`: 525 files already formatted.
- Both `checks.md` blocks, extracted and run under `sh -e` with `SDLC_BASE=$(git merge-base HEAD main)`: ALL-PASS.
- Each break run above was a named pytest run showing the `E   assert…` line and `FAILED`, then restored with Edit and green.
- Experiments behind the design:
  - xdist's controller gets a worker's `workeroutput` flag in `pytest_testnodedown` (all-deselected run, exit 5).
  - The `open` audit event fires for `__pycache__` reads, and the import system calls `os.listdir`.
  - `coverage.Coverage(data_file=None)` with `switch_context` gives per-test contexts in memory.
  - A smoke run of the recorder with coverage and `-n 2` credited `src/mod.py` to `test_uses` alone.
- No full `check` run: the script's gate runs next.

# Round 1 fix: the R15 acceptance check is rewritten so the factory can run it

The refused command was the `for f in …; do grep … "$f"; done` loop, whose `"$f"` puts a `$` outside single quotes. I rewrote the R15 section of `checks.md` as plain greps only: no variables and no `awk`. The rewritten check passes on this tree and fails on the base's `docs/CONTRIBUTING.md`. No code or tests changed in this fix.

## The new R15 check

- **The four single files.** One `grep -qE 'impact_map\.py build|impact-map\.json' <file>` line each, for `check.sh`, `tests/round_gate.py`, `tests/remote_gate.py` and `.sdlc/config.toml`.
- **The two CONTRIBUTING sections.** The old check cut out each section with `awk` and grepped inside it. Each is now one `grep -qzE` on a sentence only that section holds, and that names the map:
  - *The gate*: "a round leaves out more (657): … The map, `impact-map.json`".
  - *The round gate off this machine*: "A round whose impact map narrows it here (657, *The gate* above: `impact-map.json`, rebuilt by `tests/impact_map.py build`".
  - Every space in both patterns is `[[:space:]]+`, so a rewrap can't split them.
  - A note under the block says which sentence stands for which section.

The R14 section is unchanged. Its only `$` is in `"$SDLC_BASE"`, and it wasn't named in the refusal.

## Evidence

- I extracted the R15 `sh` block and ran it under `sh -e` on this tree: it printed `R15-PASS`.
- I ran both CONTRIBUTING patterns against the base's copy (`git show "$(git merge-base HEAD main)":docs/CONTRIBUTING.md`): both refused it, so the check can fail.
- `git status --short .sdlc/work` shows only the change folder, still untracked: the tree is unchanged beyond `checks.md`.

I didn't run the full `factory.py check`: the script's gate runs next.
