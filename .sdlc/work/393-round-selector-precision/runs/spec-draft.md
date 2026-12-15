---
id: 393
slug: round-selector-precision
kind: spec
created: 2026-12-15
updated: 2026-12-15
---

# 393 — Narrow the round-test selector to the scripts, commands and helpers a test actually uses · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Every check below is in `tests/test_round_tests.py` unless another file is named. Fixtures use the
file's own throwaway repo (`repo`) and neutral script names (`scripts/app.py`, `scripts/cli.py`,
`scripts/worker.py`, `scripts/other.py`).

Nits taken in: none

1. **R1. A started script is matched by which script it is.** A test file whose starting call's argv
   reads (through `_strings()`, as today) to the path of a known script runs on a script change
   only when the change reaches *that* script's `main()` or one of *its* `@command` definitions.
   `test_a_test_starting_one_script_skips_anothers_entry`: two scripts, each with a top-level
   `main()`. A change that reaches only `scripts/other.py`'s `main` picks the test that starts
   `scripts/other.py`, and doesn't pick the test that starts only `scripts/cli.py`. The test fails if
   either assertion flips.
2. **R2. Reach is held per script.** A definition's reach records which script owns each reached
   definition, so `main` (or a command name) defined in two scripts is reached only in the script
   whose own definition reads the changed chain. When a reference's name is defined in more than one
   script, it still resolves to every script defining it (today's widening). The R1 test covers the
   first half. `test_a_name_two_scripts_define_reaches_both` covers the second: a helper name both
   scripts define, changed in one, read by both `main`s, picks both scripts' starting tests.
3. **R3. An unreadable script still means any script.** A starting argv that holds `--script`, or a
   `kind()` script path, but names no script the checkout holds, starts any script, as do a join
   past `_joined()`'s guard (`LOST_SCRIPT`) and an unresolved own-path attribute (R4). So does a
   test that imports `uv_run` and has no call to `uv_script` whose script argument it can read. An
   argv the selector can't read at all still starts nothing, as today's docstring says.
   `test_a_test_that_runs_a_script_whole_follows_every_script` stays, unchanged, and still passes
   (`tests/test_whole.py`'s `--script x.py` and `tests/test_uv.py`'s bare import).
   `test_an_unknown_script_start_still_follows_every_script` adds the `LOST_SCRIPT` and unresolved
   `__file__` shapes.
4. **R4. A loaded script's own path is placed where it can be.** `<name>.FACTORY_SCRIPT`-style
   attributes resolve to the script that assigns that name from its own `__file__`
   (`_self_paths()`, now keyed by script). `<name>.__file__` resolves to script S when the file (or a
   tests' helper it imports the name from) binds `<name>` by loading a path that reads to S. Any
   other `<name>.__file__`, including a function's parameter, is any script.
   `test_an_own_path_attribute_names_its_script` covers both resolutions and the parameter fallback.
5. **R5. A script that names another script carries its change.** When a script T has a code change
   (anything but prose-only), each definition of every script S whose code holds T's file name as a
   string constant is reached in S. So is each definition of S that reads one of those, followed to
   a fixed point (`_reach()`, unbounded, since a start or a load can sit many hops below a command).
   S's `main` or a command among them counts as S's entry being reached (R1). A module-level
   statement of S that isn't a definition and holds T's file name makes all of S's entry points
   reached. `test_a_script_starting_another_carries_its_change`: `scripts/cli.py`'s `@command("go")`
   calls a function holding `"worker.py"`. A leaf change in `scripts/worker.py` picks the test
   running `cli.py go`, and doesn't pick a test running `cli.py`'s other command, `stay`.
6. **R6. A test that runs one command runs on that command.** When the change reaches only some of
   S's `@command` definitions (not S's `main`, and no whole-S cause from R5 or R11), a test file
   starting S runs only if a starting call in it reads, at the command position, a name among the
   reached commands. A call whose command position the selector can't read reads as running any of
   S's commands, and so does a test file holding such a call. The command position is the argv
   element right after the script path in a direct call, or the argument a tests' helper places
   there. `test_a_test_running_another_command_is_skipped` (direct call: `cli.py stay` not picked
   on a change reaching only `go`). `test_a_helper_runner_reads_its_callers_command` (through a
   helper in the fixture's `tests/`). `test_an_unread_command_runs_on_any_command` (a variable
   command, and a starred unknown).
7. **R7. A changed tests' helper picks its importers.** A changed top-level `tests/<name>.py` that
   isn't `test_*.py` and isn't `conftest.py` is a `helper` kind, not `widen`. It picks:
   - every test file that imports it (`import <name>`, `from <name> import …`), directly or through
     another tests' helper that imports it, followed to a fixed point;
   - every test file whose text names its stem or file name as a whole word (`_names()`), which
     covers `import_module("<name>")` and readers by path;
   - `ALWAYS`.
   `test_a_changed_helper_picks_its_importers` covers a direct importer, an importer through a second
   helper, a reader by name, and a non-reader left out.
8. **R8. A helper widens on doubt.** A changed helper still runs every test when the selector can't
   tell who reads it: a test file or a tests' helper that won't parse, `conftest.py`'s text naming
   the helper (a `pytest_plugins` entry is read by every test), or the helper itself won't parse
   on either side. `tests/conftest.py`, any other non-Python file at `tests/`'s top level, and
   Python in a folder under `tests/` still run everything.
   `test_an_unmapped_path_runs_everything`'s parameters keep `tests/conftest.py` and gain
   `tests/sub/helper.py` if absent. `test_a_helper_it_cant_follow_widens` covers the doubt cases.
9. **R9. The corpus still catches every real failure.** `test_a_window_failure_is_picked` passes for
   every case in `.sdlc/round-corpus.json` with `KNOWN_MISSES` unchanged (no entry added), and
   `test_the_known_misses_are_bounded` passes. `select_names(root, names)` keeps its signature and
   needs no script path. It places each name in the scripts that define it.
10. **R10. The narrowing is measured on this checkout.** `test_the_selection_on_this_repo_is_bounded`
    keeps every existing cap (none raised) and gains these, each cap the count measured as built
    and written in the test with that count:
    - one `scripts/guard.py` definition whose reach holds guard's `main()`, which picked 56 files
      before;
    - one `plugins/factory/scripts/factory.py` definition reaching a single `@command`, which picked
      75 before.
    `test_a_helper_change_on_this_repo_is_bounded` caps the files a change to `tests/in_process.py`
    picks through `select()`, which picked all 77 before. Each cap is below its "before", and the
    test fails if the narrowing regresses past it.
11. **R11. Every existing widening on doubt stays.** A module-level change, a deleted definition, a
    script with no `main()` that no loader binds, or a script that won't parse still runs every test
    that starts *any* script (`starters`), as today. A selector exception still prints `tests/`.
    `test_a_process_starting_test_waits_for_an_entry_point`,
    `test_a_bound_module_still_widens_on_doubt` and `test_a_missing_input_runs_everything` pass
    unchanged.
12. **R12. The selector still runs only `git`, writes nothing, and caches by text.**
    `test_select_names_runs_no_process`, `test_a_second_selection_parses_nothing` and
    `test_the_cache_follows_an_edited_file` pass. Each new whole-checkout product (per-script
    reach, per-script commands and own paths, the helper import graph) is cached on the texts
    alone, like `_runners()`.
13. **R13. The docstring states the new rules.** `.sdlc/round-tests.py`'s module docstring describes
    the per-script start (R1–R4), the carried change (R5), the command match (R6) and the helper
    rule (R7–R8). `test_the_docstring_states_the_bounded_rules` also asserts the words `which script`,
    `command position` and `imports`.
14. **R14. The replay is recorded in `notes.md`.** The change's `notes.md` holds a `## Replay` table.
    It has one row for each of the replayed changes (R14's set, the open question below) and these
    columns: change, files picked before, files picked after, summed seconds before, summed seconds
    after. Below the table are the totals and the commands that produced it. Checked by the
    `checks.md` section `## The replay is recorded`, an `sh` block that exits 0 only when `notes.md`
    has that heading and at least 20 table rows below it.

## Design

**What changes, in `.sdlc/round-tests.py`.**

- **Per-script reach (R2).** `references()` already returns `(own names, read names)` per
  definition. A new whole-checkout product, `_owned_defs(graph)`, tags each with its script's path,
  read by `_graph_texts()`. `_bounded()` gains a sibling, `_bounded_owned()`. It walks the same
  name graph with the same `CALLER_DEPTH` and `HUB_READERS` rules and returns `(script, name)`
  pairs: a reader is recorded with its own script. A reference still resolves by name to every
  definer, so collisions widen exactly as they do now.
  - `reach()` and `select_names()` keep their outputs for the name-level selection (tests naming
    or reading a reached definition), so every name-graph test is untouched.
  - Only the starting-test step reads the owned pairs. The hub rule doesn't change: a hub is taken
    but not followed, so a command reached only through a hub isn't reached, today or after.
- **Per-script entry points.** `commands()` becomes per script: `{script: {definition: command
  name}}`. `select_names()` replaces `bounded & ({"main"} | set(found))` with
  `entries = {script: reached}`:
  - `"main"`, when `(script, "main")` is reached;
  - the set of S's command names reached;
  - `"all"`, under R5's module-level rule.
  `starters` (R11) is unchanged and still means "every test that starts any script".
- **Carried changes (R5).** For each changed script T with a code change (not prose-only),
  `_naming(graph, T)` lists the `(S, definition)` pairs whose code holds T's file name in a string
  constant, and the module-level non-definitions of S that do. Their unbounded `_reach()` within the
  owned graph is added to the owned reach before `entries` is read. That covers a start
  (`factory.py`'s `sdlc_path()` holds `"sdlc.py"`), a load by path (`guard.py`'s `_metrics()`), and
  a read of the text (`retro.py`'s surface read of `factory.py`, bound into `sdlc.py`).
  - Nothing in `scripts/` or `.sdlc/` names `guard.py` (checked: only a comment in `guard.py`
    itself), so 392's diff narrows to what starts or reads `guard.py`.
  - `sdlc.py` reaches `factory.py`'s name through `retro.py` and `metrics.py`'s `PLUGIN_SCRIPTS`,
    both definitions, so only the commands reaching those pick up a `factory.py` change, never all
    of `sdlc.py`'s.
- **Which script a test starts (R1, R3, R4).** `_starts()` becomes `_started(scope, …) ->
  frozenset[str] | ANY`. It reads each starting call's argv strings as now and maps each string
  through `_names_script()`'s word split to the checkout's scripts:
  - a tracked script path, or a suffix of one, names that script;
  - `--script` with no script named, a `kind()`-script path the checkout doesn't hold, or
    `LOST_SCRIPT`, is ANY.
  - `_self_paths()` becomes `{name: script}`, so `factory.FACTORY_SCRIPT` names `factory.py`.
  - `<x>.__file__` names S only when `x` is bound in that file, or in the helper it's imported from,
    to a loader call or `spec_from_file_location` whose path argument reads to S; otherwise ANY.
    Today's `{f"scripts/{node.attr}.py"}` placeholder is gone.
  - `runners()` gives each starting helper definition its started set: the union over what every
    caller passes, as `helper_params()` reads it today.
  - For a test file's own calls to a helper whose starting argv is a parameter (`uv_script(script,
    …)`), the file's own passed value is read first, then the helper's union.
  - `_starting()` becomes `{test file: started}`.
- **Which command a test runs (R6).** For each test file and each script S it starts,
  `_commands_run()` reads the command position of each call that starts S:
  - in a direct call, the argv element after the element that named S;
  - through a helper, the helper's own argv build tells which of its parameters (or which element
    of a starred `*args`) fills that position, and the caller's argument there is read with
    `_strings()`.
  Strings that are S's command names make the call's set. An empty or unreadable position makes it
  ANY. The file's set for S is the union, or ANY if any call is ANY. A file with S's entry reached
  runs when the entry is `main` or `all`, when its set is ANY, or when the set meets the reached
  commands. The existing `run & argv_strings(text)` rule, which picks a test naming a reached
  command in any argv even when it starts nothing, stays.
- **Helpers (R7, R8).** `kind()` returns `helper` for a top-level `tests/<name>.py` that is neither
  `test_*.py` nor `conftest.py`. `select()` hands helpers to `_helper_importers(graph, tests,
  name)`, which takes the import closure over `_helpers()` and the test files plus the whole-word
  readers (`_names()` on stem and file name). Any doubt in R8 returns `[WHOLE]`. A changed helper
  adds no script names. It isn't a script, and the tests reading its definitions are exactly its
  importers. `factory_helpers.py` imports `in_process`, so the closure carries 388's change to
  `factory_helpers.py`'s importers and to `test_land.py`, `test_train.py` and `test_git_reads.py`,
  which import it directly.
- **Docstring (R13).** Bullet (e) is rewritten to say which script and which command. A new bullet
  covers helpers, and the first bullet's widen list loses "Python under `tests/` that isn't a
  `tests/test_*.py`" in favour of the narrower "`conftest.py`, Python in a folder under `tests/`".

**What doesn't change.** `CALLER_DEPTH`, `HUB_READERS`, `ALWAYS`, `WIDEN`, the prose-only,
docstring-reader, file-reader, text-path and listing rules, `main()`'s fallback, `round-check.sh`,
and `.sdlc/round-corpus.py`, which is only the check here. `[commands] round_check` keeps its
meaning: the landing's tip gate, ship and CI still run `./check.sh` whole.

**The replay (R14).** A throwaway command in the build session, cited in `notes.md`, never a new
tracked file:
- for each change in the set, check out its landed commit (the `Close` commit's first parent) in a
  scratch worktree under the git common dir;
- run the base branch's selector and this change's selector on the same tree, with `SDLC_CHANGED`
  set to the change's landed diff against its fork and `SDLC_FORK` set to that fork;
- sum each picked file's seconds from one `--durations=0` run of the full suite on this checkout, a
  test file's time being the sum of its tests', with `tests/` counting the whole suite.
The landed diff is a superset of any round's, so the replay errs towards picking more.

**Boundaries.**
- *Always:* widen on any doubt to exactly what today's selector runs for it. Keep `select_names()`'s
  signature. Keep every existing test in `tests/test_round_tests.py` passing without loosening an
  assertion. Names stay the only thing a narrowing step trusts beyond what it reads.
- *Ask first:* changing `CALLER_DEPTH` or `HUB_READERS`, adding a `KNOWN_MISSES` entry, raising an
  existing cap, editing `.sdlc/round-corpus.py` or its JSON, or touching `round-check.sh`.
- *Never:* run anything but `git` from the selector, write a file from it, keep a hand list of which
  script starts which, or narrow what `./check.sh` runs.

## Contracts touched

- **A round gate may run fewer tests than the full gate, never skip one its diff can make fail**
  (intent; `.sdlc/SDLC.md`, *The gate and the slow gate*). Each narrowing has a fallback to today's
  answer (R3, R6, R8, R11). R5's unbounded reach covers the cases where a script reaches another as
  a process or by path, which today's "any script" covered by accident. R9 replays every real gate
  failure the corpus holds. `.sdlc/SDLC.md`'s sentence ("the tests `.sdlc/round-tests.py` picks
  from the names the diff changed and their callers … any doubt runs every test") stays true, and
  so does `config.toml`'s `round_check` comment. No edit to either.
- **`[review] sensitive` names `.sdlc/round-tests.py` and `round-check.sh`.** The change gets the
  deep review. `round-check.sh` isn't edited. `.sdlc/round-tests.py` is in `WIDEN`, so this change's
  own rounds run the whole suite.
- **Nothing about a project or a workspace** (`tests/test_nothing_local.py`). The fixtures use
  neutral names. `notes.md` cites this repo's own changes by number, as the selector's docstrings
  already do, and holds no home path: the replay's commands write `<path-to-clone>`.
- **The scripts run on Windows** (`tests/test_windows.py`, in `ALWAYS`). The selector compares
  paths with `PurePosixPath` and git's POSIX output, as now. Its one `subprocess.run` keeps
  `encoding="utf-8"`. It writes nothing, so `newline="\n"` isn't relevant. The replay's scratch
  worktrees live in the git common dir and are removed after.
- **Modules loaded by path.** The selector is loaded by path by `tests/test_round_tests.py` and
  `.sdlc/round-corpus.py`. Its public names (`select`, `select_names`, `reach`, `commands`,
  `runners`, `starts_script`, `kind`) keep working for the corpus script. Where one changes shape
  (`commands()` per script, `starts_script()` returning the started set), every caller in those two
  files and in the suite is updated in the same change. `round-corpus.py` only calls `_touched()`
  and `_graph_files()`-level readers, which don't change.
- No host contract: nothing here is in `defaults/`, `templates/`, `scripts/` or a skill, so there's
  no `sdlc.py record`, no `drift`, and no `RETIRED_KEYS` or `TEMPLATE_READS` entry.

## Alternatives rejected

- **A hand-kept map of which script starts or loads which.** It would drift the first time a
  script gained a `subprocess` call. The repo's rule is to read what the code says (the retro's
  `surface`, `guarded()`). R5 reads file names from the scripts' own strings.
- **Bounded reach for R5's carried changes.** A start sits several hops below the command that
  causes it (`land` → `_sdlc` → `sdlc_path`), so `CALLER_DEPTH` would drop `test_land.py` on an
  `sdlc.py` change. Today's "any script" picks that test, so bounding it would be a new miss.
- **Reading only the starting call's argv strings for scripts, ignoring string constants elsewhere
  in the script.** Scripts start one another through computed paths (`sdlc_path()`, `str(script)`),
  which `_strings()` can't read. A plugin script can't run another without spelling its file name
  somewhere, so the file name is the sound unit.
- **Narrowing a helper change by its changed definitions through the name graph.** Helpers act at
  import (`in_process.py`'s `_REAL_POPEN`, its `RESET` table), so every importer depends on the
  whole module. Importer-level is the sound unit, and a definition-level step can come later if the
  replay shows it's worth it.
- **Narrowing `conftest.py`.** Its autouse fixtures (`git_identity`, `no_machine_hold`,
  `no_command_slots`, `no_memory_reading`, `no_cpu_reading`) run in every test, so a change there
  can make any test fail.
- **Selecting by test node id instead of file.** `round-check.sh` runs files, and node-level
  selection would change its contract and pytest's collection for a smaller share of the saving.
- **Coverage-based selection (a recorded run per tree).** It needs state written between runs and a
  dependency, and the selector must run only `git` and write nothing.
- **Lowering `CALLER_DEPTH` or `HUB_READERS`.** That trades misses for time. This change narrows
  only where the selector can tell, which is what the intent asks.

## Verification

- `uv run --group dev pytest tests/test_round_tests.py -q`: all pass, the R1–R13 tests included,
  with no new `KNOWN_MISSES` entry.
- `./check.sh`: green. ruff and the formatter are clean, the full suite passes, and `claude plugin
  validate --strict` passes.
- `uv run --group dev pytest tests/test_round_tests.py -q -k bounded -rA`: each new cap's test
  prints its picked set. The `guard.py` definition's set holds `tests/test_guard.py` and the tests
  reading `guard.py`, and no test that only starts `sdlc.py` or `factory.py`.
- By hand, 392's and 388's diffs replayed as in R14 (`SDLC_CHANGED=… SDLC_FORK=… uv run --quiet
  --script .sdlc/round-tests.py | wc -l` in a scratch worktree at each landed commit). Healthy: well
  under 56 files for 392, and the importers of `tests/in_process.py` rather than `tests/` for 388.
- Speed, the person's to judge: `time` of the same command on a `factory.py` change on this checkout
  stays within a second or two of the base branch's selector, since the new products are cached on
  texts like the old ones.
- `sh` the `checks.md` section `## The replay is recorded`: it exits 0.

