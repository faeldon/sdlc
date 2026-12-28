---
id: 657
slug: rounds-run-reached-tests
kind: spec
created: 2026-12-28
updated: 2026-12-28
---

# 657 — A round runs only the tests its changed files reach · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Every check below runs with no person present: a test in the suite, or a section of the change's `checks.md`. No requirement needs the coverage package, so the gate never installs it. A real map build and a real remote round are the person's, under Verification.

R1. **A round narrows by the map.** Under `pytest --round`, these must all hold: a map that R3 calls usable, `SDLC_CHANGED` set and `SDLC_FORK` set. Then, after `round_gate.deselect()`, a test the map holds is deselected when none of its reads is a line of `SDLC_CHANGED`, and kept when one is. A test's reads always include its own file. Deselected tests are reported through `pytest_deselected`, as today. The check is `tests/test_impact_gate.py::test_a_round_keeps_only_the_tests_the_changed_paths_reach`. It runs `impact_gate.narrow()` on stand-in items, then `pytest --co -q --round` in a child on a fixture map named by `SDLC_IMPACT_MAP`, and fails if a reached test is cut or an unreached one is kept.

R2. **What is never narrowed.** These are always kept:
   - a test the map has no record of;
   - every id in `static_gate.STATIC`;
   - every test in the files `impact_gate.ALWAYS_FILES` names, the shape files;
   - every test the map flags `whole` (R9).

   The check is `test_impact_gate.py::test_tests_the_map_cannot_place_always_run`, parametrized over the four kinds. A further test fails when an `ALWAYS_FILES` entry no longer exists.

R3. **When nothing narrows.** In each of these cases the round collects exactly what `round_gate.deselect()` alone keeps:
   - there is no map, or the map won't read (bad JSON, a wrong `version`, a malformed shape);
   - the map's commit is not an ancestor of `SDLC_FORK` (`git merge-base --is-ancestor`), or `SDLC_FORK` is unset;
   - the map was built more than `impact_gate.MAX_AGE` (2 days) ago, or its time won't read or lies in the future;
   - `SDLC_CHANGED` is unset;
   - a changed path is not among the map's `files`;
   - a changed path is in `impact_gate.REACHES_ALL`. That list holds `check.sh`, `pyproject.toml`, `uv.lock`, `.github/workflows/gate.yml`, `tests/conftest.py`, `tests/round_gate.py`, `tests/static_gate.py`, `tests/failed_gate.py`, `tests/remote_gate.py`, `tests/impact_gate.py` and `tests/impact_map.py`.

   The check is `test_impact_gate.py::test_nothing_narrows_when` (parametrized, one case each; the ancestry and age cases use a scratch repo). `test_impact_gate.py::test_every_gate_module_reaches_all` fails when `conftest.py` or `remote_gate.py` imports a module from `tests/` that `REACHES_ALL` doesn't name.

R4. **Every other mode selects as today.** With a usable map in place, a plain run, `--failed`, `--static` and `--rest` each collect exactly what they collect with none. `--rest` stays the complement of `round_gate.deselect()`'s leave-out, not of the narrowed round. The check is `test_impact_gate.py::test_only_a_round_reads_the_map`, one case per mode, run as children told `SDLC_IMPACT_MAP`. `test_round_gate.py::test_rest_and_round_split_the_suite` keeps passing, since R5 gives its children no map.

R5. **No test's child narrows unasked.** A session-scoped autouse fixture in `conftest.py` sets `SDLC_IMPACT_MAP` to the empty string, which means no map. It does so on a `MonkeyPatch` of its own, as `no_memory_reading_beneath` does. So a `pytest --round` that a test starts in this checkout never reads the machine's map unless the test names one. The check is `test_impact_gate.py::test_a_test_sees_no_map`, which fails when the variable is anything but empty inside a test.

R6. **A round that cuts every test passes.** Under `--round`, pytest's exit 5 is a pass when the map's narrowing deselected at least one test and left none collected, and only then. A shard whose files the narrowing cut entirely then passes. The check is `test_impact_gate.py::test_a_round_narrowed_to_nothing_passes`, with its pair: an empty `--round` run that the map didn't empty still exits 5.

R7. **The map is built by hand, from the base branch.** The command is `uv run --group dev --with coverage python tests/impact_map.py build`. It works like this:
   - It clones the main checkout into a temp folder and checks out the tip of the base branch that `sdlc.py config` resolves (`git.base`). The temp folder is removed on every way out.
   - It runs the whole suite there once, with per-test coverage contexts that its own pytest plugin sets through coverage's API (`Coverage.switch_context`, no pytest-cov) and the audit hook of R8 and R9.
   - It writes `impact-map.json` into the git common dir through a temp file and `os.replace`. The map records `version`, the base commit, the UTC build time, every tracked path at that commit (`files`), and each test id's reads, seconds and `whole` flag. Reads are indices into `files`, and paths are POSIX.
   - On a red suite, or any failure before the write, it writes nothing and leaves an existing map as it was.

   The check is `test_impact_gate.py::test_the_builder_assembles_the_map`, which builds from stand-in coverage contexts, hook logs and timings, and `::test_a_red_build_writes_nothing`. Both stand in the suite run, so neither needs the coverage package.

R8. **What a test module reads as it is imported reaches its tests.** The hook credits each file opened or listed while a test module is collected to every test of that module. A read under `__pycache__` is credited to the `.py` file it caches. A helper module is imported once per process, so each test file's static import closure over `tests/` adds the helpers it imports or loads by path. That closure reuses the load scan that `test_round_gate.py` runs for `TRIGGERS`, moved to where both use it. The check is `test_impact_gate.py::test_import_time_reads_reach_every_importer`. It runs the hook in a child, with no coverage, on a fixture tree where two test modules import a helper that holds only constants and one reads a data file at import. It fails unless each test's record holds what its module read.

R9. **Tests that read the whole repo are flagged.** The hook records directory listings (`os.listdir`, `os.scandir`). It records the repo root itself as `.`, which the measurement's hook never matched. A test that listed the root, or `impact_gate.WHOLE_DIRS` (20) or more of the repo's directories, is flagged `whole`. The check is `test_impact_gate.py::test_a_root_listing_flags_whole`, a child run of the hook.

R10. **The remote round carries what it narrows by.** Only in `run`'s round mode, and only when R3's checks pass on the helper's own `SDLC_CHANGED` and `SDLC_FORK`, the scratch commit carries `tests/remote_gate_impact.json`. That file holds the map and the full changed list, one file so they can't travel apart. It is added to the temp index alone, as `carry_times()` carries the times. A carry that fails at any step leaves the index as `git add -A` made it, and the runner then doesn't narrow. `--full` and `--failed` never carry it. The check is `test_remote_gate.py::test_the_scratch_commit_carries_the_impact_only_in_round_mode`, with `::test_a_failed_impact_carry_leaves_the_tree_as_added`.

R11. **The runner selects what the local round would.** `shard_command()` behaves differently when the checkout holds `tests/remote_gate_impact.json` and `changed_set` is `true`. Then its pytest gets `SDLC_IMPACT_MAP` naming that file and `SDLC_CHANGED` holding its full list. Without the file it runs as today, and `SDLC_BROWSER=required` stays in every case. `split()` takes the map's per-test seconds:
   - a file weighs its kept tests' seconds;
   - a file whose map-held tests were all cut weighs nothing;
   - a file the map holds no test of keeps today's weight;
   - `BROWSER_FILES` are still seated on `BROWSER_SHARD` first.

   The check is `test_remote_gate.py::test_a_shard_narrows_as_the_local_round_does`, which compares the runner's selection with `narrow()` on the same map and paths, and `::test_split_weighs_the_kept_tests_and_keeps_the_browser_pin`.

R12. **Kept times stay whole-file times.** A shard prints no `TIME_TAG` line for a file the map's narrowing cut any test from, as it prints none for a `left_out()` file. The check is `test_remote_gate.py::test_a_narrowed_file_reports_no_time`.

R13. **No landing stands on a narrowed round.** A test fails when this repo's `.sdlc/config.toml` sets `[commands] land_rest`, saying that rounds narrow and `--rest` no longer completes them. The check is `test_impact_gate.py::test_no_land_rest_while_rounds_narrow`.

R14. **Nothing builds the map but the person.** No call to `impact_map.py` appears in `check.sh`, `.github/workflows/gate.yml`, `tests/conftest.py` or `tests/remote_gate.py`. `gate.yml` is unchanged from the base. `pyproject.toml`'s `dev` group gains no package. `tests/impact_gate.py` imports nothing outside the standard library and this repo's `tests/`. The check is the `checks.md` section *Nothing builds the map and nothing is added*.

R15. **The docs say what a round leaves out.** These places say what a round leaves out under the map, how to rebuild the map (the R7 command) and when (within `MAX_AGE`, from a checkout whose base branch is current):
   - `check.sh`'s header;
   - `round_gate.py`'s and `remote_gate.py`'s docstrings;
   - the `[commands] round_check` comment in `.sdlc/config.toml`;
   - `docs/CONTRIBUTING.md`, *The gate* and *The round gate off this machine*.

   The check is the `checks.md` section *The docs name the map*, which greps each place for `impact_map.py build` or `impact-map.json`.

## Design

**Two new modules.**
- `tests/impact_gate.py` is the reader. It has no third-party import and is loaded by `conftest.py` and `remote_gate.py` as `round_gate` is. It owns `MAP_FILE` (`impact-map.json`), `MAP_ENV` (`SDLC_IMPACT_MAP`), `MAX_AGE`, `WHOLE_DIRS`, `REACHES_ALL` and `ALWAYS_FILES`. Its functions:
  - `load(path)` returns the map, or None for anything that won't read.
  - `usable(map, changed, fork, root, now)` returns why the map can't narrow, or None. It applies R3's checks; the ancestry check is skipped when the map came by a named `MAP_ENV` path (below).
  - `cut(map, changed)` gives the test ids the map rules out.
  - `narrow(items, map, changed)` gives kept and dropped, as `round_gate.deselect()` does.

  `ALWAYS_FILES` starts as `static_gate.files()` (`test_skills.py`, `test_feature_map.py`, `test_nothing_local.py`) plus `test_defaults.py`, `test_windows.py`, `test_modules.py` and `test_output_checks.py`. These files read the repo's source by shape and are fast.
- `tests/impact_map.py` is the builder, run by hand alone. It holds the pytest plugin (contexts per node id, seconds summed over a test's phases from `pytest_runtest_logreport`, a collecting-module marker for R8) and the hook's `sitecustomize.py`. The builder writes that file into a temp folder it puts on `PYTHONPATH`, so Python children (`uv run --script` included, since `host_env()` keeps `PYTHONPATH`) record their opens too. It imports `coverage` only inside `build`, so the gate never needs it. It productises the measurement's builder and hook, with three differences:
  - the root listing is recorded (R9);
  - `__pycache__` reads map back to their source (R8);
  - contexts are set by the plugin, not read in pytest-cov's `nodeid|run` shape.

**Where the map is found.** `MAP_ENV` unset means `<git common dir>/impact-map.json`, given the full R3 check against `SDLC_FORK`. Set but empty means no map: R5 sets it so for every test. Set to a path means that file. Only the remote runner sets a path, to a file the helper wrote after the full check, since the runner's shallow checkout can't run the ancestry check. So the runner skips the ancestry check and applies the rest. A person who names a path by hand takes that check on themselves.

**`conftest.py`.** `pytest_collection_modifyitems` changes only on the `--round` branch. After `round_gate.deselect()`, `impact_gate` narrows the kept items when `usable()` says so, then both deselected sets go to `pytest_deselected`. `--rest` keeps calling `round_gate.deselect()` alone. The plain, `--failed` and `--static` branches are untouched. `pytest_sessionfinish` gains R6's rule. It reads a flag the collection hook leaves on `config.stash`, so it never reloads the map. Each xdist worker reads the same file and reaches the same selection. A rebuild that replaces the map in the middle of a gate's collection could make workers disagree. xdist then fails that gate loudly ("different tests collected"), so the failure is visible, never silent. This is why the docs say to rebuild when no gate runs.

**The remote side.**
- `Gate.carry_impact()` sits beside `carry_times()` and is called in `scratch_commit()` only in round mode. It runs `usable()` on the helper's own env, writes `{map, changed}` to the temp folder, `hash-object -w`s it and `update-index --add --cacheinfo`s it at `IMPACT_PATH`. Any exception leaves the index as it was. The dispatch's `changed` and `changed_set` inputs stay as `reduced_changed()` makes them, so `gate.yml` needs no new input and `check_workflow()` keeps passing.
- `shard_command()` reads `IMPACT_PATH` when `changed_set` is true. `split()` gains an optional `weights` argument (file to kept seconds) over today's weighing. `shard()` adds `impact_gate.cut()`'s files to the set it prints no time for.

**Edge cases.**
- A rename's two sides are both in `SDLC_CHANGED`, so the old path, known to the map, reaches its readers.
- A new file is unknown to the map, so nothing narrows (R3). That is the intent's rule, and the price of it is below.
- Change folders are never in `SDLC_CHANGED` (`_changed_with_fork()`).
- A patch round gives `SDLC_FORK` as the change's fork, the same rule.
- The factory's gate record digests `SDLC_CHANGED` alone, so two attempts on the same paths can select differently when the map was rebuilt between them. Each attempt is still a true run of what it selected, and no landing reuses a round attempt here (R13).

**Conventions.** Every `write_text` passes `newline="\n"` and `encoding="utf-8"`. Every text `subprocess.run` names `encoding="utf-8"`. Paths compared with git's output are `as_posix()`, and every path is `realpath`ed before it is made relative, since macOS temp folders sit behind `/private`.

## Contracts touched

- **484's `--round`/`--rest` pair: this change narrows the promise.** 484 says `--rest` runs exactly what `--round` left out. Under a usable map, that stops being true: `--rest` stays the complement of the `TRIGGERS` leave-out alone, and the tests the map cut are run by neither. The intent accepts this on one condition, that no landing stands on a round. This repo sets no `land_rest` (565), and R13 makes setting one fail the gate. Re-enabling `land_rest` here would now need its own change, which would either teach `--rest` the map or keep rounds unnarrowed.
- **The landing tip stays full.** `land_remote` runs `run --full`, which never carries the map. `check` is plain `./check.sh`, which never reads it. `bisect_check` uses `--failed`, which is untouched (R4).
- **571: the remote round runs what the local one would.** It is kept by one function, `impact_gate.narrow()`, run on the same map and the same full paths on both sides (R11). When the carry fails, the runner runs today's `--round`. That is a superset of what the local round would run, never a subset.
- **`check_workflow()`: a remote round falls back when `gate.yml` differs from the mirror's.** `gate.yml` is unchanged (R14), so no fallback starts and the mirror needs no update.
- **The factory's gate record.** The map is state the record doesn't see (Design, *Edge cases*). Nothing in `plugins/` changes.
- **AGENTS.md: the plugin knows nothing about a host.** Nothing under `scripts/`, `plugins/`, `defaults/`, `guide/` or `templates/` changes. This is this repo's own gate alone.
- **AGENTS.md: script dependencies.** The PEP 723 block and the `dev` group are unchanged. Coverage comes in only through the builder's `--with` (R14).
- **AGENTS.md: the scripts run on Windows, and Nothing about a project or a workspace.** The new code is under `tests/` and follows the same text and subprocess rules. No doc names a machine's path or the measurement's scratch folder.
- **`[review] sensitive`.** `check.sh` and `tests/remote_gate.py` are on the list, so ship's deep review runs.
- **The private mirror.** The carried file holds repo paths, test ids and seconds. It goes only where the scratch commit already goes: after GitHub says the mirror is private, never to a branch.

**Boundaries.** The change always keeps the landing tip and every non-round mode as they are today, and always falls back to today's `--round` when in doubt. It would ask first before adopting any of these: replacing `TRIGGERS`, a different age limit, adaptive shard counts, or `land_rest` back. It never builds the map in a gate, a runner or a landing, never commits the map, never edits `gate.yml`, and never touches the plugin's shipped code.

## Alternatives rejected

- **A test-planner agent choosing the tests.** The person asked about it first. Selection in code is cheaper, repeatable, and makes no paid model call per round.
- **Function-level selection** (median 0.51 against 0.60). It would save about $2 more a window. It needs an AST diff, a function map, and has a blind spot: tests that read source as text or run it in a child. 11 of 27 `sdlc.py` changes and 29 of 44 `factory.py` changes had module-level hunks, which fall back to the whole file anyway.
- **Replacing `TRIGGERS` with the map** (0.68). The saving lives only in the intersection. It would have caught one escape (590) that `TRIGGERS` missed, and it stays the person's open call (below).
- **Adding every path changed on the base since the map's commit.** `sdlc.py` sits behind every test-second and changed in 27 of 87 changes, so the map would stop narrowing within hours. Drift is bounded by `MAX_AGE` and the ancestry check instead.
- **A static scan of each test's source.** It measured 0.682 against 0.684 without it, and the hook's listings already flag the tests that read the whole repo. The module import closure of R8 is a different, narrower scan; see the questions.
- **An adaptive shard count.** It needs a `gate.yml` input and a mirror update, for about $1.7 more a window and 0.7 minutes of wall back. Four shards stay fixed.
- **Building the map automatically** (in a gate, a landing or a daily job). A build costs about 1.3 times a full suite. Run per landing, it would eat the saving; run unseen, a red base would leave a stale map without anyone knowing.
- **Keeping the map in the tree, or committing it.** It is per-machine state, like the kept times. In the tree it would be a changed path in every round and would ride a branch.
- **Two carried files, or the runner rebuilding the selection from the dispatch's paths.** Two files can travel apart, and a map without the full list would cut tests that a non-trigger path reaches. The dispatch carries trigger lines alone, and widening it means editing `gate.yml`.
- **pytest-cov, pytest-testmon or another selection plugin.** These would be new dependencies, which the intent's constraints rule out.
- **The subtraction: retiring `TRIGGERS` and `round_gate.py`, or pruning the slow tests instead.** Retiring `TRIGGERS` is the 0.68 option above. Pruning is retro's pruning pass, a separate question from which tests a round needs.

## Verification

- `./check.sh` passes: ruff, the format check, `pytest --static`, the suite with the new and edited tests, and the validates. `uv run --group dev pytest -q tests/test_impact_gate.py tests/test_round_gate.py tests/test_remote_gate.py` passes on its own.
- The person builds a real map, about 1.3 times a suite, local, unpaid: `uv run --group dev --with coverage python tests/impact_map.py build`. It is healthy when it ends by naming the base commit, the test count (about 11,000), the share of tests with child-process reads and the number flagged `whole`, and `impact-map.json` sits in the directory `git rev-parse --git-common-dir` names. A red base suite prints that it wrote nothing.
- The person then runs a local narrowed round from a change's worktree: `SDLC_CHANGED=README.md SDLC_FORK=$(git merge-base main HEAD) ./check.sh --round`. pytest's `deselected` count is well above the same run with `SDLC_IMPACT_MAP=` set, which gives today's count, and the gate is green. Run again with `SDLC_CHANGED=tests/conftest.py`, the counts match today's.
- A remote round against the real mirror (`./check.sh --round --remote` with `gate.mirror` set) spends runner minutes, so it is the person's alone. It is healthy when it passes, each shard's pytest line shows deselected tests, and the run's billed minutes fall toward the measured 21 a run against 27. Its `remote-gate-times.json` gains no time for a narrowed file.
- After 2 days with no rebuild, the same local round deselects only what `TRIGGERS` does. This shows the age limit taking effect.

