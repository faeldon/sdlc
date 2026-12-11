---
id: 336
slug: round-selector-reach
kind: spec
created: 2026-12-11
updated: 2026-12-11
---

# 336 — A round gate on a shared script runs the tests that change can reach, not most of the suite · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

Each requirement below is checked by `tests/test_round_tests.py` or `tests/test_windows.py`, which `./check.sh` runs. A round gate runs them too, since a change to `.sdlc/round-tests.py` widens to `tests/`.

1. R1. **The caller reach is bounded.** For each changed definition, the reach is computed as follows:
   - its direct readers are always taken;
   - from there, readers are followed up to `CALLER_DEPTH` hops, 2 by default, counted from the changed definition;
   - a reached definition with more than `HUB_READERS` direct readers (a hub, measured from the code, never listed by hand) is taken, but nothing past it is followed.

   A test file runs when it reads a definition in that bounded reach in its code, or asks for one as a fixture. New tests in `tests/test_round_tests.py`, each on a scratch repo:
   - one fails if a test reading only a caller three hops up is picked;
   - one fails if a test reading only a reader of a hub (fan-in above `HUB_READERS`) reached at hop 1 is picked;
   - one fails if, when the changed definition is itself a hub, a test reading its direct caller is not picked.
2. R2. **A test naming a changed definition still runs, and a two-hop caller's test still runs.** `test_a_changed_function_selects_its_tests_and_its_callers_tests` passes unchanged. `test_a_caller_through_a_chain_is_found_to_a_fixed_point` passes with its body unchanged (outermost → middle → helper is two hops). Its name and docstring change to say "within `CALLER_DEPTH`", and `pytest -q tests/test_round_tests.py` fails if it is picked no longer.
3. R3. **A quoted command name counts only in an argv position.** A command reached by R1's bounded reach picks a test file only where its name appears as a string constant in one of these positions:
   - a positional argument of a call;
   - an element of a list or tuple literal passed to a call (positionally or as `args=`);
   - an element of a list or tuple literal assigned to a name.

   Checks:
   - a new test fails if a file holding the command name `tidy` only as `{"place": "tidy"}`, `x == "tidy"`, `assert y == "tidy"` or `for c in ("tidy",)` is picked;
   - a new test fails unless `run_script(root, "tidy")` and `argv = ["tidy"]` are both picked;
   - `test_a_command_run_through_main_is_found_by_its_name` (`main(["tidy"])`) passes unchanged.
4. R4. **Rule (e) needs an entry point when it can tell.** This applies when every changed script defines a top-level `main()` and none made a module-level change. In that case the process-starting tests (`starts_script()`) are picked only if the full, unbounded caller fixed point of the changed definitions holds `main` or a definition registered with `@command`. Otherwise they are picked on any script change, as today: a script with no `main()`, a module-level change, or a script that won't parse.

   Checks:
   - a new test fails if a process-starting test is picked for a change, in a `main`-holding scratch script, to a definition that no command and no `main` reaches;
   - a new test fails if such a test is not picked when a `@command` definition reaches the change;
   - `test_a_test_that_runs_a_script_whole_follows_every_script` and `test_only_a_test_starting_a_script_follows_every_script` pass unchanged, because their `app.py` has no `main()`.
5. R5. **The selection on this repo is bounded.** A new `select_names(root, names)` picks as `select()` does for those definitions changed alone, with no git call. It is run on this checkout (`ROOT`) for each of `evidence_problems`, `queue_order`, `cmd_ready`, `render_issue`, `folder_ignores` and `_resolve_trunk`. A new test fails if any of them picks more than half its before-count from the intent's table: at most 21, 28, 12, 14, 31 and 34 files, `ALWAYS` included.
6. R6. **Misses are bounded against the window's real failures.** `tests/test_round_tests.py` holds a corpus as data. It has one case for each round gate or land gate attempt with `Verdict: FAIL` in changes 321–335 whose tail names a failing `tests/test_*.py`. Each case holds the change number, the script definitions its landed diff touched (those that still exist), and the failing file.

   A parametrized test asserts `select_names(ROOT, names)` picks that file. A `KNOWN_MISSES` mapping holds the cases the narrowed selector misses, each with a one-line reason. A new test fails if any of the following happens:
   - a case outside `KNOWN_MISSES` is missed;
   - a case in `KNOWN_MISSES` is picked;
   - `KNOWN_MISSES` holds more than a fifth of the corpus;
   - the corpus is empty.
7. R7. **The widening contracts are unchanged.** These existing tests pass unchanged:
   - `test_the_always_run_set_always_runs` (`ALWAYS`);
   - `test_an_unmapped_path_runs_everything` (`WIDEN`, unmapped paths);
   - `test_a_missing_input_runs_everything`;
   - `test_main_prints_the_selection_one_a_line` (an error prints `tests/`);
   - `test_a_module_level_change_selects_by_file`;
   - `test_a_deleted_function_counts_as_changed`;
   - `test_a_changed_test_runs`;
   - `test_a_text_path_selects_the_tests_naming_it`;
   - `test_an_untracked_script_counts_whole`;
   - `test_a_script_that_wont_parse_runs_the_tests_naming_it`;
   - `test_a_local_sharing_a_name_is_no_reference`;
   - `test_a_test_reaching_a_change_through_its_helpers_runs`;
   - the four `round-check.sh` tests;
   - `test_this_repo_sets_and_guards_its_round_check`.
8. R8. **`select_names()` runs no process.** A new test monkeypatches `subprocess.run` in the loaded selector module to raise, then calls `select_names(ROOT, {"queue_order"})`. It fails if the raise fires. `tests/test_windows.py` still lists `.sdlc/round-tests.py` and passes.
9. R9. **The docstring states the new rules.** A new test fails unless `.sdlc/round-tests.py`'s module docstring names `CALLER_DEPTH`, `HUB_READERS`, "argv" and `main()`. It also fails unless `rounds.CALLER_DEPTH` and `rounds.HUB_READERS` are ints at least 1.

## Design

Everything stays in `.sdlc/round-tests.py` and `tests/test_round_tests.py`. `round-check.sh`, `factory.py`, `scripts/` and `.sdlc/config.toml` are untouched.

**Bounded reach (R1).** `_reach(defs, names)` stays as the full fixed point, because R4 uses it. Alongside it, `_bounded(defs, names, depth=CALLER_DEPTH, hub=HUB_READERS)` works like this:
- It builds the reverse index once, mapping each name to the definitions reading it. That index is also each definition's fan-in.
- It walks breadth-first from `names`, with a seen set so cycles end.
- Hop 1 always takes every direct reader.
- A definition taken at hop 1 or later whose fan-in exceeds `hub` is added but not expanded.
- It stops at `depth`.

A new `reach(root, names)` returns `(bounded, full)` from one parse of `_graph_files()`. `callers()` keeps its unbounded meaning. The defaults are `CALLER_DEPTH = 2` and `HUB_READERS = 10`. The builder may tune them, recording the choice in `decisions.md`, as long as R1, R5 and R6 pass.

**Argv-position quotes (R3).** `commands()` is unchanged. A new `argv_strings(text)` walks a test's AST and collects string constants in R3's positions. It returns every word when the text won't parse, which widens. The quoted rule becomes `{commands()[d] for d in bounded if d in commands()} & argv_strings(text)`. That replaces `any(q in text for q in quoted)`.

**Rule (e) with an entry point (R4).** `select()` already knows, for each changed script, whether it is loose (`changed_names()`), and `spans()` tells whether the script defines a top-level `main`. The process-starting tests are picked when either of these holds:
- any changed script is loose or has no `main`;
- `full` holds `main` or a key of `commands()`.

**`select_names(root, names)` (R5, R6, R8).** This is the part of `select()` that follows the changed names, with no git call. It reads the test texts and returns the files picked by:
- `ALWAYS`;
- the tests naming a changed definition;
- the tests reading the bounded reach in code;
- the argv quotes;
- R4's rule, taking each name's script as `main`-holding and not loose.

`select()` calls it after `changed_names()`, so the round gate and the live-repo tests run the same code.

**The corpus (R6).** The builder extracts it once, by git reads of history:
- the window's `build/round-*.gate.md` and `build/land-*.gate.md` before each `Close` commit;
- the `FAILED tests/test_x.py::…` and `tests/test_x.py:NN:` lines in the tails;
- the definitions each change's landed commit touched, read by `changed_names()` against that commit's parent in a throwaway worktree outside the repo.

What is committed is the output, as data, with a comment naming how it was drawn. It is never a script. A round's own tree isn't in history (`round-<N>.files` holds hashes), so the landed diff stands in for it. That diff is a superset of a round's, so it errs toward picking, and the test's docstring says so. A case whose definitions no longer exist is left out, and the count left out is noted in that docstring.

**Edge cases.**
- A changed definition with no readers: `ALWAYS`, the tests naming it, and R4's rule.
- A changed hub: its direct readers are still taken.
- `.sdlc/*.py` tools define `main()`, so R4 applies to them as to `sdlc.py` and `factory.py`.

## Contracts touched

- **`[commands] round_check` (321; `.sdlc/SDLC.md`, *The gate and the slow gate*).** The landing's tip gate, ship and CI still run `./check.sh`, and `round-check.sh` and `factory.py` are unchanged. `SDLC.md`'s "the names the diff changed and their callers; any doubt runs every test" stays true, so it isn't edited. Every doubt-path still widens (R7).
- **The selector runs nothing but `git` and writes nothing (its docstring).** Kept. `select_names()` runs no process (R8), and the corpus extraction is the builder's one-off, never in the selector.
- **`[review] sensitive` names `.sdlc/round-tests.py`.** The change gets the deep review. Nothing here alters `[review]`.
- **The scripts run on Windows (AGENTS.md; `tests/test_windows.py`).** No platform-only import, no new subprocess, and no new `write_text`. R8 keeps it on the list.
- **Script dependencies inline (AGENTS.md).** `round-tests.py`'s PEP 723 block stays `dependencies = []`. Only the standard library is added.
- **Never name `main` in a git call (`test_no_git_call_names_main_itself`).** The selector makes no new git call. The corpus is data, not a git call.
- **Nothing about a project (`tests/test_nothing_local.py`).** The corpus names only this repo's own change numbers and test files.
- **The suite's shape (`tests/test_suite_shape.py`).** New tests ask only for fixtures they use, with `monkeypatch` in R8 used.
- **This repo's process docs hold only its answers (`tests/test_defaults.py`).** `.sdlc/SDLC.md` isn't edited.
- **The intent's constraints.** `ALWAYS` doesn't grow (R7), nothing in `scripts/` or the host contract changes, and an error still prints `tests/`.
- **A guarantee weakened on purpose.** Under rule (b), a test reaching a changed definition through any chain ran in the round. After this change, some of those run only at the landing tip, where a miss costs an ejection and a fix. R6 bounds how often that happens on the window's real failures. This is the trade the intent asks for, stated here so it isn't read as a side effect.

## Alternatives rejected

- **Direct callers only (depth 1), as the seed suggested.** This misses a test calling `cmd_x`, which calls a helper, which calls the changed definition. That is the window's common integration shape.
- **A hand-kept hub list (`load_config`, `_resolve_trunk`, `_git`).** It goes stale as code moves. Fan-in measured from the graph needs no upkeep.
- **A depth limit alone.** `_resolve_trunk` → `load_config` → every command is two hops, so depth alone barely cuts a hub change.
- **Dropping rule (e).** A test that starts `sdlc.py` reaches a change through `main()`'s argv dispatch, which the name graph can't see. R4 keeps rule (e) wherever an entry point reaches the change, and keeps it always where it can't tell.
- **Skipping a docstring-only or comment-only diff (seed 2026-12-10-8).** This is a separate idea in the register, with its own risk, and the intent doesn't name it.
- **Fixing `_joined()`'s guard (nit 2026-12-10-9).** Same file, but the intent doesn't name it.
- **Replaying each round's exact tree.** It isn't in history: snapshots hold hashes and no agent commits.
- **A measuring script under `.sdlc/`.** R5 and R6 are the measurement, kept by the gate. A script would be a second copy of `select_names()`.

## Verification

Run by the factory with no person present:

```bash
uv run --group dev pytest -q tests/test_round_tests.py   # R1–R9: every case passes
uv run --group dev pytest -q tests/test_windows.py       # R8: round-tests.py still clean on its list
./check.sh                                               # ruff, format, the full suite, both validates: green
git diff --stat "$(git merge-base HEAD "$(git rev-parse --abbrev-ref origin/HEAD)")" -- round-check.sh plugins/factory scripts .sdlc/config.toml   # empty
```

Healthy output: every test passes, and the `git diff --stat` prints nothing.

The person's, read after the build, with nothing gated on it:

- **The before and after table in the change's `notes.md`.** The builder writes it, giving for each of the six definitions the count before (from the intent) and after, the hubs the walk stopped at with their fan-in, the corpus size, and each `KNOWN_MISSES` entry with its reason. Read it against the intent's table.
- **M24's round median in the next retrospective.** Before this change it is 383s for a build round and 317s for the round check, and it is expected to fall toward 160s.

Boundaries:
- **Always:** widen on doubt; keep `ALWAYS`, `WIDEN` and the landing's full check as they are.
- **Ask first:** loosening an R5 bound, raising R6's miss share, or changing `round-check.sh`'s contract. If depth 2 and a fan-in of 10 can't meet R5 without breaking R2, R6 or R7, the builder escalates with the measured counts instead.
- **Never:** touch `scripts/` or the factory, take in a nit or idea the intent doesn't name, or let the selector run anything but `git`.

