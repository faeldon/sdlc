---
id: 321
slug: fast-round-gate
kind: spec
created: 2026-12-08
updated: 2026-12-08
---

# 321 — A build round's gate runs only what the round's diff can affect · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

**Read this first: an import graph of whole files would select almost the whole suite here.**
Tests load `scripts/sdlc.py` by path, and 57 of the 75 test files do it (`spec_from_file_location`).
`sdlc.py` in turn loads `retro.py`, `closing.py`, `metrics.py` and the rest. So a map of whole
files picks nearly the full suite for any round that touches `sdlc.py` or `factory.py`, which is
most rounds. The design below goes one level finer: it maps the top-level names a diff changes
(functions, classes, constants) to the test files that name them, closed over the scripts' own
callers. This is still "found from the code, never guessed", but it is a choice, and it is flagged
under the questions after the spec. Nothing in the suite can check the 60-second target, because
a timing on a shared machine is no deterministic check, so that target goes in Verification and
in the retrospective's figures.

Nits taken in: none

R1. `[commands] round_check` is a config key, `None` by default, in `CONFIG_KEYS`. `sdlc.py config`
    shows it as null when unset and as the string when set, and setting it raises no unknown-key
    warning. `test_round_check_is_a_commands_key` (tests/test_config_resolution.py) fails without
    it.
R2. A build round's gate (`factory.py gate NNN`, without `--land`) runs the base branch's
    `[commands] round_check` when the base branch sets both `round_check` and `check`. It never
    reads the checkout's own value. `test_a_round_gate_runs_the_base_branchs_round_check`
    (tests/test_factory_gate.py) sets one command on the base branch and another in the checkout,
    and fails unless the record's `Command:` is the base branch's.
R3. With `round_check` unset on the base branch, a round gate runs `check` and writes the same
    record as today, with no `Scope:` line. With `check` unset, it refuses as today, whatever
    `round_check` says. These tests fail on any difference:
    `test_without_round_check_the_round_gate_is_unchanged`,
    `test_round_check_alone_gates_nothing`, and the existing
    `test_the_record_is_the_factorys_shape_line_for_line` (tests/test_hand_gate.py), which stays
    green unedited.
R4. Some gates always run the full commands, whatever `round_check` says:
    - `gate --land` runs `check`, and `gate --land --build` runs `build`. Neither record has a
      `Scope: round` line.
    - `factory.py check` and `sdlc.py gate` (the hand gate) both run `check`.

    `test_the_landing_gate_runs_the_full_check` and `test_check_and_the_hand_gate_stay_full`
    (tests/test_factory_gate.py, tests/test_hand_gate.py) fail if any of these runs `round_check`.
R5. A round check runs with two environment values set:
    - `SDLC_CHANGED`: the paths `_changed_paths()` gives, joined by `\n`.
    - `SDLC_FORK`: the merge base of the base branch and `HEAD`, as a full sha.

    `child_env()` always strips both from what it inherits and sets them only for a round check,
    so neither the full check nor an agent session sees a stale value.
    `test_the_round_check_is_told_its_paths_and_fork` and
    `test_no_other_command_sees_the_changed_paths` (tests/test_factory_gate.py) fail without this.
R6. In some cases a round gate runs `check` instead of `round_check`, as a full attempt, and its
    JSON output carries `scope: full` and a `why`:
    - a changed path holds a newline;
    - the joined list is longer than `CHANGED_MAX` (16384) bytes;
    - there is no merge base.

    `test_a_round_gate_falls_back_to_the_full_check` (tests/test_factory_gate.py) is parametrized
    over the three cases and fails if any of them runs `round_check`.
R7. An attempt that ran `round_check` carries a `Scope: round` line right after its `Command:`
    line. Every other attempt carries none.
    - `factory.py`'s `read_gate_file()` and `factory_records.read_gate_attempts()` both read the
      line as `scope`: `round`, or else `full`.
    - The `SCOPE_RE` regex is the same in both scripts. `test_the_copies_are_the_factorys`
      (tests/test_hand_gate.py, extended) fails if they differ.
    - `test_a_round_attempt_says_its_scope` (tests/test_factory_gate.py) fails if the line or its
      reading is missing.

    The gate's JSON output names `scope` too.
R8. `factory_records.pipeline_counts()` gives three new things:
    - each gate attempt's `scope`;
    - `scoped`: whether any round attempt has scope `round`;
    - `gate_ejections`: the change's `runs/ejections.jsonl` rows whose cause is `gate`.

    From these, the retrospective's `_pipeline()` adds `round_check` over the landed changes that
    were scoped: `changes`, `missed` (those with one or more gate ejections), `ejections`, `rate`
    and `n`. The rate is null, never 0, when there is nothing to divide by. `_gate_spreads()` adds
    a `round_check` spread of the scoped attempts' seconds and waits. The report's Quality
    pipeline part prints `- Round-check misses: m of n changes (rate r).`, and its Speed part
    prints the round-check gates' seconds. `test_the_retro_counts_round_check_misses` and
    `test_round_check_misses_need_a_scoped_change` (tests/test_retro.py) fail without these.
R9. The repo's `.sdlc/config.toml` sets `round_check = "./round-check.sh"`. Its `[review] sensitive`
    names `round-check.sh` and `.sdlc/round-tests.py`, beside `check.sh`.
    `test_this_repo_sets_and_guards_its_round_check` (tests/test_round_tests.py) fails if either is
    missing.
R10. `round-check.sh` is fail-fast like `check.sh`. When `SDLC_CHANGED` or `SDLC_FORK` is unset,
     it runs `./check.sh` and exits with its code. Otherwise it runs, in order:
     - `ruff check` and `ruff format --check` on the changed `.py` files that still exist, and
       neither when there are none;
     - pytest, with `-q -n "${SDLC_CPUS:-auto}"`, on the files `.sdlc/round-tests.py` prints, with
       no tolerance for exit 5;
     - the two `claude plugin validate --strict` runs.

     `test_round_check_delegates_without_its_inputs` and `test_round_check_runs_its_steps_in_order`
     (tests/test_round_tests.py) run it with a fake `uv` and `claude` on `PATH` that log their argv.
     They fail on a wrong command, order or exit code. They are not marked portable.
R11. `.sdlc/round-tests.py` reads `SDLC_CHANGED` and `SDLC_FORK` and prints the test files to run,
     one per line. When the selection is the whole suite, it prints `tests/`. Each rule below
     fails one test in tests/test_round_tests.py, run on a scratch repo holding a small script and
     tests:
     - a. A changed path that no rule maps selects the whole suite
       (`test_an_unmapped_path_runs_everything`). Unmapped includes `pyproject.toml`, `uv.lock`,
       `check.sh`, `round-check.sh`, the selector itself, `tests/conftest.py` and any non-`test_`
       file under `tests/`.
     - b. A changed top-level definition in a `.py` under `scripts/`, `plugins/factory/scripts/`
       or `.sdlc/` selects every test file whose text names it. It also selects, to a fixed point
       across those scripts, every test file that names a definition whose body names one already
       selected (`test_a_changed_function_selects_its_tests_and_its_callers_tests`). A changed
       line is read from `git diff -U0 $SDLC_FORK`, on both sides, so a definition the diff
       deleted counts as changed (`test_a_deleted_function_counts_as_changed`).
     - c. A changed line outside every definition (an import, a module statement) selects every
       test file that names the script's file name
       (`test_a_module_level_change_selects_by_file`).
     - d. A changed or added `tests/test_*.py` is selected (`test_a_changed_test_runs`).
     - e. A test file that runs a script as a process (its text holds `uv_run` or `--script`) is
       selected on any change to a script
       (`test_a_test_that_runs_a_script_whole_follows_every_script`).
     - f. A changed path elsewhere (a skill, an agent, a doc, `templates/`, `defaults/`, `guide/`,
       `evals/`) selects every test file whose text names the path, its file name, or one of its
       parent folders' names (`test_a_text_path_selects_the_tests_naming_it`).
     - g. The always-run set, `ALWAYS` in the script, is selected every time:
       `test_skills.py`, `test_nothing_local.py`, `test_defaults.py`, `test_modules.py`,
       `test_windows.py` and `test_suite_shape.py` (`test_the_always_run_set_always_runs`).
     - h. An untracked file counts as changed in all of its lines
       (`test_an_untracked_script_counts_whole`).
R12. `.sdlc/round-tests.py` keeps the scripts' Windows rules. It joins `tests/test_windows.py`'s
     list of scripts beside `.sdlc/function-heat.py`, so the existing Windows tests fail on a
     breach.
R13. The docs say what changed, and `test_the_docs_name_round_check`
     (tests/test_factory_docs.py) fails if `docs/REFERENCE.md` (the `[commands]` block and *Three
     commands, three questions*) or `plugins/factory/README.md` doesn't name `round_check`. The
     same change also updates:
     - AGENTS.md's factory paragraph, where `_run_check()` runs the base branch's
       `[commands] check`;
     - `.sdlc/SDLC.md`'s *The gate and the slow gate*.

## Design

**The key.** `[commands] round_check` sits in `.sdlc/config.toml` beside `check`, because every
host command lives there. It is added to `sdlc.py`'s `CONFIG_KEYS`, so `config` resolves it and an
unknown-key warning never fires. No core skill runs it, so nothing joins `READS_CONFIG`. The
factory reads it the way it reads `check`, `build` and `build_when`: from the base branch alone,
through `_base_command(root, base, "round_check")` in `plugins/factory/scripts/factory.py`.

**Choosing the command in `cmd_gate()`.**
- With `land`, nothing changes: it runs `check`, or `build` with `--build`.
- Without `land`:
  1. `check = _base_check()`, and a refusal when it is None, as today.
  2. `fast = _base_command(..., "round_check")`.
  3. When `fast` is set, the gate builds the handoff. `fork` is `_git(root, "merge-base", base,
     "HEAD")`, the one `_changed_paths()` computes. `_changed_paths()` gets a small refactor so
     both come from one call, `_changed_with_fork()`, which returns `(fork, paths)`; the landing's
     existing callers keep `_changed_paths()` as a wrapper.
  4. The gate runs `fast`, unless a rule in R6 sends it to `check`. In that case the attempt is
     full, and `why` says which rule.

**`_run_check()`** stays the one place the factory runs a host's command. It gains an optional
`extra: dict[str, str] | None`, merged into `child_env(jobs)`. `child_env()` adds `SDLC_CHANGED`
and `SDLC_FORK` to the names it strips, which are today only the loops' markers. So the full check,
`factory.py check`, the build, the UI server, the screenshot command and `claude` never see a value
inherited from a parent run. Only `cmd_gate()` passes `extra`, and only for a round check. The
hand gate builds its own env in `sdlc.py`, and that env is unchanged. The hand gate keeps running
`check`, because:
- `needs_of()` lets its green record clear the approver's `gate` reasons;
- for a change built by hand, it is the full proof short of ship's own gate.

**The record.** One line is added to the attempt section, and only for a round check:
`Command: <round_check>\nScope: round\n`. A full attempt's section is byte-identical to today's, so
the hand gate's line-for-line test and every record in history read as before. `read_gate_file()`
in `factory.py` and `read_gate_attempts()` and `gate_attempts()` in `scripts/factory_records.py`
each read `Scope:` with one regex, `SCOPE_RE`, pinned. An attempt without the line is `full`.
`verdicts`, the approver and the landing judge a round's verdict exactly as before: PASS is PASS.
The scope matters only to the figures.

**Counting a miss.** A miss is a gate failure at the landing that the round check let through. The
train already attributes a red tip to a change: it bisects by prefix and ejects that change with
cause `gate`, written to the change's `runs/ejections.jsonl` (`landing._record_ejection()`).
`pipeline_counts()` already reads those rows. It gains `scoped` and `gate_ejections`. `retro`'s
`_pipeline()` gains `round_check`, computed over the landed changes with `scoped` true:
- `changes`: how many there are;
- `missed`: those with at least one gate ejection;
- `ejections`: the total number of gate ejections;
- `rate`: `missed / changes`, null with none.

This is an upper bound. A prefix can fail because the change met the changes before it in the
train, not only because of a test the round check skipped, and the docs and the report say so.
No new trailer is added, and the metrics contract is untouched: the retrospective reads the run's
files from history, as it does for every other pipeline figure.

**This repo's round check: `round-check.sh`** sits beside `check.sh`, holds the same header comment
and `set -euo pipefail`, and does the following:
- With either input missing, which is what happens when a person runs it by hand, it runs
  `exec ./check.sh`.
- Otherwise it lists the changed `.py` files from `SDLC_CHANGED` that still exist, and runs `ruff
  check` and `ruff format --check` on them when there are any.
- It runs pytest on the output of `uv run --quiet --script .sdlc/round-tests.py`.
- It runs both validates.

A sibling script under the repo's own name keeps the full check's file unchanged.

**The selector: `.sdlc/round-tests.py`** is PEP 723 and standard library only, like
`.sdlc/function-heat.py`. It is the repo's own, and it reads git through `subprocess.run` with
`encoding="utf-8"`. Its rule throughout is that a selection only ever widens: any doubt prints
`tests/`.
1. Read the inputs, and print `tests/` when either is missing.
2. Map each changed path to a kind. The kinds are: a script `.py`, a test file, a text path (f),
   or unmapped (a).
3. For each script, parse the file at HEAD and at `SDLC_FORK` with `ast`. Take the top-level nodes
   whose line spans meet the `-U0` hunks, on the new side for added and changed lines and the old
   side for deleted ones. Collect their names. A hunk that meets no node is a module-level change
   (c). A file that won't parse on either side is a module-level change.
4. Close over the callers. Build a name graph of every top-level definition in every script, where
   an edge means a node's body has an `ast.Name` or `ast.Attribute` whose `.attr` equals a name.
   This includes `sdlc.<name>` and `factory.<name>`, through the live bindings `AGENTS.md`
   describes. Add each definition that names one already in the set, until nothing changes.
   Over-selection from short or shared names (`main`, `run`) is accepted.
5. Select every test file whose text holds a name in the set as a whole word, plus the files from
   rules (c) to (h), plus `ALWAYS`.
6. Print the files, sorted.

The selector judges nothing and runs nothing but `git`.

**Edge cases.**
- A round with no changed paths still runs `ALWAYS` and the validates.
- The change that lands this still runs the full check in its own rounds: the base branch has no
  `round_check` until it lands, and a change can't lighten its own gate.
- A busy answer (`[park] exit`) from a round check parks the change as one from `check` does. The
  parking code reads only the exit code and the output.

## Contracts touched

- **The gate is the base branch's command, never the change's.** `round_check` is read through
  `_base_command()` alone, as `check` is (R2). The new script and the selector are `[review]
  sensitive` (R9), as `check.sh` is. The selector is run from the checkout under test, exactly as
  `./check.sh` is today: the base branch fixes the command's name, and the change's copy of the
  script runs. This is the same trust `check` already gets. A change that edits either file gets
  the deep review, and autopilot holds it when `[autopilot] guards` names `[review] sensitive`.
- **`_run_check()` is the only place the factory runs a host's command.** It still is. The AGENTS.md
  sentence that names only `check` and `build` gets `round_check` added. That is a doc made true
  again, not a policy change.
- **A host with no new key behaves exactly as today.** The default is `None`, and a full attempt's
  record is byte-identical (R3). This is additive: the process doc's *An additive change goes by
  its size* covers a new key whose default keeps today's behaviour. It is Tier 2 here for its size
  and its reach into the gate.
- **Nothing reaches the base branch less checked than today.** The landing train's tip gate, its
  build, ship's Step 1 gate, the hand gate, `factory.py check` and CI all keep `check` (R4).
  Nothing in `.github/workflows/` changes.
- **The loops' markers never reach a host command** (`child_env()`). It now also strips the two
  handoff values, and the change adds no new route by which a marker could leak.
- **The scripts run on Windows.** Every new `subprocess.run` names `encoding="utf-8"`. Nothing uses
  `shell=True` beyond `_sh()`. Every `write_text` passes `newline="\n"`. Paths are compared as git
  prints them (`-z` via `_git_z`, as `_changed_paths()` already does). The selector joins
  `test_windows.py`'s script list (R12). `round-check.sh` is bash, as `check.sh` is.
- **Pinned copies between factory and core.** `SCOPE_RE` and the attempt's `scope` reading live in
  `factory_records.py` under `factory.py`'s names, pinned by `test_the_copies_are_the_factorys`.
  No other core file names the record (`tests/test_modules.py`).
- **Metrics trailers are a contract.** None is added or redefined. The miss count comes from
  records already committed with the change.
- **Never `main` in a git call.** The selector diffs against `SDLC_FORK`, a sha, and the factory
  uses `base` as it does today.
- **Nothing local.** The selector and its tests name no project, and their fixtures use neutral
  names.
- **The skills.** No `SKILL.md` or `allowed-tools` changes. No skill runs `round_check`.

## Alternatives rejected

- **A map of whole files from imports.** 57 of the 75 test files load `sdlc.py` by path, and
  `sdlc.py` loads most of the other modules. Any round touching either big script would select
  nearly everything, and that is most rounds.
- **Selecting tests by coverage (pytest-testmon or similar).**
  - It needs a coverage database per base commit, which the repo would have to build, store and
    refresh.
  - It misses every script a test runs through `uv run --script` or a subprocess, which coverage
    doesn't trace.
  - It adds a dependency to the PEP 723 block and the `dev` group.
- **The selector in the plugin.** The plugin knows nothing about how a host lays out its tests.
  Mechanism versus policy: the plugin hands over the paths and the fork, and the host decides.
- **The check finding its own changed paths from the base.** It would need the base's name and a
  second copy of the factory's rules: leave out the change folders, count untracked files, both
  sides of a rename. Those must match the landing's `_changed_paths()` (246). One definition,
  passed down, is safer.
- **A `{paths}` placeholder in the command.** Every path would have to be quoted through `sh -c`
  and through Windows. An environment value needs no quoting.
- **The hand gate or `factory.py check` running the round check.** The hand gate's record clears
  the approver's `gate` reasons and stands as a hand-built change's full proof. `factory.py check`
  is, by its docstring, an agent's full run.
- **Pytest marks for a "fast" set.** Kept by hand, they drift, and the intent asks for a selection
  found from the code, not guessed.
- **A `factory.toml` key.** It is a host command, and host commands live in `[commands]`, read from
  the base branch.
- **Widening the round check after a miss, on its own.** That is out of the intent's scope. The
  retrospective counts the misses, and a person decides what to change.

## Verification

- `./check.sh` exits 0. Its pytest summary counts more passed tests than the base branch's, with no
  new skips, and `claude plugin validate --strict` passes twice.
- `uv run --group dev pytest -q tests/test_round_tests.py tests/test_factory_gate.py
  tests/test_hand_gate.py tests/test_retro.py tests/test_config_resolution.py
  tests/test_factory_docs.py` is green.
- The person checks the target after landing, since it is a timing on a shared machine. On the
  next few factory rounds, `build/round-<N>.gate.md` shows `Scope: round`, and its `Seconds:`
  should be under 60 for a round that doesn't touch a widening path. `sdlc.py retro`'s pipeline
  shows the `round_check` seconds spread beside the full round gates of the window before, and
  `Round-check misses: m of n`, where a healthy figure is a small `m`.
- Optionally, the person replays the selector offline before relying on it. For a few recent
  `Close` commits, set `SDLC_FORK` to the change's merge base and `SDLC_CHANGED` to its `git diff
  --name-only`, then run `uv run --quiet --script .sdlc/round-tests.py`. Read how many test files
  each picks; a pick of `tests/` means the rules widened.
- CI is unchanged: `.github/workflows/check.yml` still runs the full suite.

