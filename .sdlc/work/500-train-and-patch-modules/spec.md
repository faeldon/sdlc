---
id: 500
slug: train-and-patch-modules
kind: spec
created: 2026-12-20
updated: 2026-12-20
---

# 500 — Move `landing.py`'s train and patch-round code into modules of their own · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Unless a line says otherwise, every test named below is in `tests/test_modules.py`.

1. **R1. Both modules are loaded by path, bound live, and read nothing while they load.**
   `factory.py` loads `plugins/factory/scripts/train.py` and `plugins/factory/scripts/patch_round.py`
   by path, once each (`_load_train()`, `_load_patch_round()`). It binds each module's `factory` to
   `_Names(globals())` and wraps each module's `cmd_*` with `_memo_commands()`. Neither module reads
   `factory` while it loads. Neither has a `# /// script` block, `__file__` or `__name__`, and
   neither imports or loads `sdlc.py`. The check is the parametrised tests, each with a row for both
   modules: `test_the_modules_are_loaded_by_path`, `test_the_modules_are_bound_live`,
   `test_the_modules_read_nothing_while_loading` and `test_the_factory_never_loads_sdlc_py`. Also,
   `test_every_command_function_opens_the_memo` (`tests/test_git_reads.py`) must find a `cmd_` in
   `train` and in `patch_round`. Each of these fails while a module is imported, loaded twice, left
   unbound or left unwrapped.
2. **R2. The train lives in `train.py`.** A new `TRAIN_NAMES` set holds:
   - every entry `LANDING_NAMES` holds today, but for the thirteen R3 keeps;
   - `write_train`, `build_due`, `_train_build`, `_run_steps`, `_deploy_stop`, `deploy_said`,
     `landed_tip`, `_replay`, `_conflict_stages`, `REPLAYED` and `LAND_RESOLUTION`.

   `test_the_train_lives_in_train` fails while any of these is defined in `landing.py` or
   `factory.py`, or is missing from `train.py`.
3. **R3. `landing.py` keeps the landing.** `LANDING_NAMES` shrinks to `cmd_land`, `cmd_land_close`,
   `cmd_land_check`, `_train_moved`, `cmd_land_verdicts`, `land_verdict`, `checks_clearance`,
   `checks_sha`, `cmd_precheck`, `_unlanded`, `kept_at_landing`, `carried_fix` and
   `read_fix_words`. `test_the_landing_lives_in_landing` still passes.
4. **R4. The patch round lives in `patch_round.py`.** A new `PATCH_NAMES` set holds two groups:
   - from `factory.py`: `cmd_patch`, `patch_offer`, `patch_question`, `patch_preview`, `patch_kept`,
     `patch_reviews`, `patch_fixes`, `patch_mended`, `patch_review_due`, `patch_lines`,
     `patch_build_id`, `_patch_diff`, `read_patch_words`, `patch_verdicts`, `_record_patch_end`,
     `cmd_patch_verdicts` and `_patch_task`;
   - from `landing.py`: `patch_unamended` and `patch_amended`.

   `test_the_patch_round_lives_in_patch_round` fails while any of them is defined in `factory.py` or
   `landing.py`, or is missing from `patch_round.py`.
5. **R5. The patch round's neighbours stay where they are.** A new `PATCH_STAYS` set stays defined
   in `factory.py`:
   - the round's record readers, which core's copies are pinned to and the gate reads:
     `patch_path`, `patch_rounds`, `read_patch_ask`, `patch_asks`, `patch_state`, `done_patches`;
   - `worktree_tree`, `_patch_cfg` and `_patch_command`;
   - the adapters `cli_patch` and `cli_patch_verdicts`.

   The patch round's landing commit stays in `landing.py`: `_amend_patch`, `_write_amended`,
   `_patch_plan`, `_patch_item`, `_patched_line` and `PATCH_STRAYS`. `patch` and `patch-verdicts`
   stay in `factory.py`'s `COMMANDS`, with today's help lines and arguments. The check is
   `test_the_patch_rounds_neighbours_stay`, which fails if any of these names is taken by
   `patch_round.py` or if either command's `run`, `about` or argument names change. It also fails if
   a constant moves: `test_patch_round_defines_no_constant` requires the module's only top-level
   assignment to be `factory = None`, as `holding.py`'s is.
6. **R6. The line holds in every direction.** `PAIRS` gains a row for `train.py` and one for
   `patch_round.py` against `factory.py`. Every row's sibling list names all eight modules but its
   own, so `test_the_line_between_script_and_module_holds` checks both new modules.
   `test_the_line_between_landing_and_its_modules_holds` (new) checks between modules, and fails in
   either case:
   - `landing.py` defines a function that `train.py` or `patch_round.py` reaches (as
     `factory.landing.<name>`), but that nothing in `landing.py` names and `factory.py` doesn't reach
     as `landing.<name>`. That function should have moved.
   - `landing.py` reaches a function of `train.py` or `patch_round.py` that isn't in that module's
     named set. That function should have stayed.
7. **R7. No name is left behind as a second copy.** `test_no_name_is_defined_twice_across_the_split`
   fails if `train.py` or `patch_round.py` defines, at top level, a name that `factory.py`,
   `landing.py` or the other new module also defines (the `factory` binding aside). So no alias can
   keep `factory.landing.cmd_train` reachable while the code calls another copy.
8. **R8. The commit stays in `landing.py`.** `test_the_train_and_the_patch_round_commit_nothing`
   fails if either new module contains any of these:
   - a git argv whose verb is `commit`, passed to `_git_run`, `_git` or `subprocess` under any owner;
   - a `_sdlc([...])` call naming `ship` or `close`;
   - a `_land_commit` or `_amend_patch` call.

   The train's amend of a change's records goes through `factory.landing._amend_record()`. The two
   guards that today read only `landing.py` read all three files:
   - `test_landing_starts_git_only_through_its_runner` (`tests/test_train.py`) finds no `subprocess`
     git call in `train.py` or `patch_round.py`;
   - `test_every_landing_call_to_an_own_script_command_is_pinned` (`tests/test_land.py`) still finds
     exactly `["preflight", "ship", "ship"]` across the three files.
9. **R9. The train stays reviewed at full depth.** `.sdlc/config.toml`'s `[review] sensitive` names
   `plugins/factory/scripts/train.py`. `test_the_landing_code_is_reviewed_in_depth`
   (`tests/test_factory_depth.py`) lists it among its modules, so it fails while a diff touching
   `train.py` reviews light. `patch_round.py` is not listed (Design, *Review depth*).
10. **R10. Core's pins move with what they pin.**
    - `test_the_run_lock_name_is_a_pinned_copy` and `test_the_train_state_name_is_a_pinned_copy`
      (`tests/test_board.py`) compare `factory_records.TRAIN_RUN_LOCK` and `TRAIN_STATE` against
      `factory.train`'s.
    - `test_landed_tip_is_the_factorys` reads `landed_tip` from `train.py`.
    - `TRAIN_LOG` stays `factory.py`'s and stays in `test_every_shared_name_is_the_factorys`.
    - The `cmd_resolve` and `_rebase_settling` rows of `GIT_OVERRIDES`, `GIT_ENV_GIVEN` and
      `GIT_PASSED` are keyed `train.py`, with the values they hold today.
    - `test_each_git_call_keeps_its_overrides`, `test_each_override_is_passed_where_it_is_set` and
      `test_every_git_call_gets_git_env` pass, and `GIT_CHILDREN_FLOOR` is unchanged.
11. **R11. A round that touches the train still runs the train's slow tests.**
    - `tests/round_gate.py`'s `_LANDING` names `plugins/factory/scripts/train.py`.
    - `UNTRIGGERED` names `plugins/factory/scripts/patch_round.py`, with the reason "tested by
      test_patch_round.py; the landing's full gate runs the rest".

    The check is `test_every_load_of_a_left_out_file_is_named` and `test_every_trigger_path_exists`
    (`tests/test_round_gate.py`), plus a new assertion there:
    `"plugins/factory/scripts/train.py" in round_gate.TRIGGERS["tests/test_train.py"]` and in
    `TRIGGERS["tests/test_land.py"]`.
12. **R12. Every list that names the factory's scripts names the new ones.**
    - `tests/test_windows.py`'s script list names both modules, so the platform-import, `encoding=`
      and `newline=` rules cover them.
    - `FACTORY_SCRIPTS` names both, so `test_every_host_command_gets_child_env` scans `_run_one()` and
      `_run_group()` where they now live.
    - `.sdlc/function-heat.py`'s `FILES` names both, as `test_function_heat.py` already requires.
      Its output stays under `retro.EVIDENCE_LIMIT`, `TOP` lowered as far as that test needs and no
      further (Design, *The heat indicator*).
13. **R13. No local hides a loaded module.** `test_no_factory_function_shadows_a_new_module` fails
    if a function in `factory.py` binds a local named `train` or `patch_round` (assignment, walrus,
    loop target or parameter). Today three functions bind `train`; they are renamed.
14. **R14. Each new module's docstring is its contract.** Two tests read the module docstrings. Each
    fails if the docstring lacks any of the rules listed for it, or `tests/test_modules.py` and
    `live view`.
    - `test_the_train_docstring_holds_the_rules`, for `train.py`: `TRAIN_STATE`, `git common dir`,
      `TRAIN_STEPS`, `reusable_gate()`, `build_due()`, `--eject`, `reset --keep`, `TRAIN_RUN_LOCK`,
      `RUN_STEPS`, `resolve --onto`, `land --close`, `--stop`, `undo`, `factory.FACTORY_SCRIPT`,
      `_amend_record()` and `landing.py`.
    - `test_the_patch_round_docstring_holds_the_rules`, for `patch_round.py`: `build/patch-<k>`,
      `ask record`, `cmd_patch()`, `patch_offer()`, `patch_verdicts()`, `patch_review_due()`,
      `PATCH_FIXES`, `.amended`, `_amend_patch()`, `landing.py`, `NO_PATCH_AUTOPILOT` and
      `factory_records.py`.
15. **R15. The docs say where each piece lives.** The check is `checks.md` section *The docs point
    to the two modules*, which passes when all of these hold:
    - AGENTS.md's factory paragraph and `plugins/factory/README.md` name `train.py` and
      `patch_round.py`.
    - `docs/CONTRIBUTING.md`'s Layout has a `| \`plugins/factory/scripts/train.py\` |` row and a
      `| \`plugins/factory/scripts/patch_round.py\` |` row, and `landing.py`'s row no longer says
      "and train".
    - `landing.py`'s docstring names both modules.
    - No comment or docstring in `scripts/board.py`, `scripts/factory_records.py` or
      `scripts/retro.py` still calls a name that moved `landing.py`'s.
16. **R16. `landing.py` is shorter by what moved.** The check is `checks.md` section *`landing.py`
    is shorter by what moved*: `landing.py` holds fewer than 4,000 lines and `train.py` more than
    1,500.
17. **R17. No behaviour changes, and no test was loosened to make the move pass.** `./check.sh`
    passes. `checks.md` section *Tests changed only in how they reach a moved name* goes through the
    change's diff of `tests/` line by line:
    - It first normalises both sides: `factory.train.` and `setattr(factory.train,` read as
      `factory.landing.`; `factory.patch_round.` and `setattr(factory.patch_round,` read as
      `factory.` and `setattr(factory,`; `TRAIN_PY` reads as `LANDING_PY`; whitespace is stripped.
    - It then fails if any removed line holding `def test_` or `assert` doesn't appear in the same
      file's added text.
    - The files whose lists R1, R6, R8–R13 change are exempt: `test_modules.py`, `round_gate.py`,
      `test_round_gate.py`, `test_windows.py`, `test_factory_depth.py`, `test_git_reads.py` and
      `test_function_heat.py`.

## Design

### The split

| Goes to | What | Why there |
|---|---|---|
| `train.py` | `cmd_train()` and its `--begin`, `--eject`, `--stop`, `--run`, `--cancel`; the state (`TRAIN_STATE`, `train_path()`, `write_train()`, `_log_train()`, `train_live()`, `train_names()`, `train_onto()`); `_train_reading()` and the steps it names (`TRAIN_STEPS`); the tip's gate and build and their reuse (`train_gating()`, `_train_gate()`, `reusable_gate()`, `land_rest_for()`, `leak_lines()`, `build_due()`, `_train_build()`); the put-back (`_put_back()`, `_landing_commit()`, `landed_tip()`); the ejection and its carried fix (`_record_ejection()`, `_carry_fix()`); the run loop (`TRAIN_RUN_LOCK`, `TRAIN_RUN_ENV`, `TRAIN_CANCEL`, `RUN_STEPS`, `run_lock()`, `_run_one()`, `_run_group()`, `_run_plan()`, `_run_steps()`, `_run_loop()`, `_deploy_stop()`, `deploy_said()`); and `resolve` (`cmd_resolve()`, `_rebase_settling()`, `_settle_counter()`, `_conflict_stages()`, `_write_resolution()`, `_replay()`, `LAND_RESOLUTION`, `REPLAYED`, with the helpers only it calls) | the train's subject, about 1,800 + 400 lines today (3323–5555) |
| `patch_round.py` | the round's commands and their own readers from `factory.py` (R4's list), and `patch_unamended()` and `patch_amended()` from `landing.py` | the round's subject, about 700 lines |
| stays in `landing.py` | `land`, `land --close` (with `_train_moved()`, `_train_followed()` and `register_only()`, its answers to a moved base), `land-check`, `land-verdicts`, `precheck`, the dispositions, the signals and the read-only list, every commit (`_land_commit()`, `_amend_record()`, `_amend_patch()`, the patch round's landing-commit reading), and the helpers both halves call (`_git_run()`, `_stage()`, `_status_entries()`, `_land_refused()`, `_amend_plain()`, `_is_ancestor()`, `_tree_changed()`, `carried_fix()`) | the landing, and the one place the factory commits |
| stays in `factory.py` | every patch constant, regex and record path (`PATCH_RECORDS`, `PATCH_*_RE`, `PATCH_TASKS`, `PATCH_STEPS`, `PATCH_FIXES`, `NO_PATCH_AUTOPILOT`); `TRAIN_LOG`; the records' readers (R5); the `@command` adapters | core's copies are pinned to `vars(factory)`; the retrospective reads the registry as text |

Membership follows one rule, the one `tests/test_modules.py` already holds. A function lives in a
module when it is that module's named entry, or when only code there calls it. A function that both
halves call stays where it is, and the other half reaches it through the binding. Where R2–R5 name a
function, the name settles it. For the helpers they leave unnamed, R6's two tests decide, and
`plan.md` lists the result.

`cmd_resolve()` goes with the train. It reads and writes the train's state (`train_names()`,
`write_train()`, `_stacked_now()`, `_train_cleared()`). Its `--onto` is the train's `resolve` step
in `TRAIN_STEPS` and `RUN_STEPS`, and its replay is keyed by the state's kept stages. Outside a
train it takes only `--onto <base>`, which is the same rebase with no state. It is also one of the
four branch moves the train's docstring must state.

### How the halves reach each other

Every module stays bound to `factory.py` alone, never to a sibling, as `autopilot.py` already
reaches `factory.landing.<name>`:
- `train.py` calls `factory.landing._amend_record()`, `factory.landing._git_run()` and the rest;
- `landing.py` calls `factory.train.train_names()`, `factory.train.write_train()` and
  `factory.patch_round.patch_unamended()`;
- `factory.py` calls `train.<name>` and `patch_round.<name>`;
- autopilot's two train calls become `factory.train.train_running` and `factory.train.RUN_UNDER_WAY`,
  and `deploy_said` becomes `factory.train.deploy_said`.

Because every call goes through the binding when it runs, a test's stand-in set on
`factory.train.<name>` reaches every caller. Each name is defined once (R7), so there is no second
copy that a stand-in could miss.

`_load_train()` and `_load_patch_round()` sit beside `_load_landing()`, in the same shape: the
module is loaded by path, `mod.factory = _Names(globals())` is set, then `_memo_commands(mod)` runs.
`_Names`' docstring and `_load_landing()`'s docstring list the new modules. Nothing in any module is
read at load, so load order among the three doesn't matter. The steps still run through
`factory.FACTORY_SCRIPT`: `_run_one()` moves unchanged, and the new module has no path of its own.

### Constants

The train's own constants move with it: `TRAIN_STATE`, `TRAIN_RUN_LOCK`, `TRAIN_CANCEL`,
`TRAIN_RUN_ENV`, `TRAIN_STEPS`, `RUN_*`, `RERUN`, `PUT_BACK`, `REUSED_RE`, `ROUND_GATE_RE`,
`REUSED_GATE_RE`, `LAND_FIX_CARRIED`, `UNMADE_FIX`. Core's pins of the first two already compare
against the module, not `vars(factory)`, so they move with it (R10). `TRAIN_LOG` is `factory.py`'s
and stays.

A constant moves only with its whole commented block, as `landing.py`'s docstring says today. The
patch round's constants all stay in `factory.py` (R5), because `factory_records.py`'s copies are
pinned against `vars(factory)`.

### Tests

The tests change only in how they reach a moved name:
- in `test_train.py`, `test_land.py`, `test_board.py`, `test_prompts.py`, `test_autopilot.py`,
  `test_patch_round.py`, `test_factory_decisions.py`, `in_process.py` and `train_driver.py`:
  `factory.landing.<x>` becomes `factory.train.<x>`, and `factory.<x>` becomes
  `factory.patch_round.<x>`;
- in `in_process.py`, the two stand-ins and `_step()`'s `_run_env` go on `factory.train`.

`monkeypatch.setattr` raises on an attribute that no longer exists, so a stand-in left on the old
owner fails loudly. R17's check keeps every assertion as it was.

### Review depth

`train.py` takes the code that moves a host's branches (`resolve --onto`, `--eject` and `--stop`'s
`reset --keep`), so it joins `[review] sensitive` (R9). `patch_round.py` moves no branch and commits
nothing, since R8 keeps the amend in `landing.py`. Listing it would put about 700 lines of
patch-round commands, light today in `factory.py`, under full depth. The cost of leaving it off is
that two readers from `landing.py`, `patch_unamended()` and `patch_amended()`, lose full depth. Each
is about 10 lines and only tells which done rounds are already in the landing commit. The code that
decides what that commit stages stays in `landing.py`.

### The round gate

`train.py` joins `_LANDING`, so a round that touches it brings back the slow tests of
`test_train.py` and `test_land.py`, as a change to `landing.py` does now. `patch_round.py` goes in
`UNTRIGGERED`. Its bulk came from `factory.py`, which was untriggered, and the landing's full
`./check.sh` runs what a round leaves out.

### The heat indicator

`test_function_heat.py` requires every factory script in `FILES`, and also requires the widest
output to stay under `EVIDENCE_LIMIT` (20,000). Two more files add `2 × TOP` rows each, about 4 KB,
which likely breaks that bound at `TOP = 10`. The build lowers `TOP` to the largest value that
passes, and records it as a default in `decisions.md`. This touches only this repo's own retro
indicator; nothing a host runs changes. The next retrospective will read every moved function as
rewritten once, by this change.

### Shadowing

`factory.py` binds a local `train` in three functions: lines 4824, 4867 (a walrus) and 4900. None
of them reaches the module today, but a later edit that did would read a dict. They become `found`,
`placed` and `state`, which changes no behaviour, and R13 keeps the name free.

### Two versions in one run

A `train --run` begun before this lands holds the old `landing.py` in memory, and after its close
starts steps through the new `factory.py`. The reverse can't happen within a run. Neither side
notices the other, because nothing either reads changes: the CLI (`train`, `resolve`, `land`,
`gate --land`), the state file's name and JSON, the run lock's name, `TRAIN_RUN_ENV` and the step
JSON all stay as they are. An autopilot run under way ends at the landing, by `code_changed()`, as
it does for any change to the factory's code.

### Boundaries

- **Always:** move code whole, docstrings and comments with it. Reach every moved name where it is
  defined. Rekey each pin to the moved name's new home.
- **Ask first (an ESCALATE with the choice):**
  - any edit to a moved function's body beyond `factory.<owner>.` prefixes;
  - lowering `TOP` below 8;
  - any test change R17's check can't read as a reach change;
  - adding `patch_round.py` to `[review] sensitive`.
- **Never:** change a command's name, flags, help or JSON; change a state, lock, env or record name;
  leave an alias of a moved name; move a commit out of `landing.py`; edit `sdlc.py`'s logic (only
  docstrings and comments in core change).

## Contracts touched

- **Modules loaded by path, never imported (AGENTS.md, *Modules loaded by path*).** Both modules
  are loaded once by `spec_from_file_location` and bound to a live view of `factory.py`'s globals.
  Neither imports a sibling, and neither reads `factory` at load (R1). AGENTS.md's paragraph gains
  the two names (R15).
- **`landing.py` is the one place the factory commits, through `sdlc`'s own `ship` and `close`.**
  Every `git commit`, every amend and every `_sdlc` `ship`/`close` call stays in `landing.py` (R8),
  and the train reaches the amend through `factory.landing._amend_record()`. One thing to read
  plainly: the rebase that stacks a change (`resolve --onto`) and its `--continue` move to
  `train.py`. They replay the change's existing commits onto a new base, and `--continue` records
  the resolution in the replayed commit, exactly as they do today from `landing.py`. AGENTS.md
  counts these as branch moves that print their undo, not as the factory committing. The design
  keeps that reading. If you read "commits" to cover a rebase, `cmd_resolve()` has to stay in
  `landing.py`: that is the first open question.
- **A branch moves only by `resolve --onto`, `land --close`, `train --eject` and `--stop`, each
  printing its undo.** Three of the four move to `train.py` unchanged. `land --close` stays. The
  train's docstring states the rule (R14).
- **`[review] sensitive` is read from the base branch, so a change can't lighten its own review.**
  This change touches `landing.py`, which is listed, so it is reviewed at full depth itself.
  `train.py` is listed in the same commit and takes effect once it is on the base. Until then no
  other change can touch `train.py`, because it exists only on this branch.
- **Core's copies are pinned (`tests/test_modules.py`, `tests/test_board.py`).** The patch round's
  constants and record readers stay in `factory.py`, so `test_every_shared_name_is_the_factorys`
  and the `patch_reading()` pin don't move. The train's two names and `landed_tip()` are pinned
  against the module they move to (R10).
- **Every git call gets `git_env()`; every child gets `child_env()` or is named.** The moved code
  starts git through `factory.landing._git_run()` or `factory._git()`, as before, and the override
  rows are rekeyed with unchanged values (R10). `_run_one()` and `_run_group()` stay in `OWN_ENV`
  by name, and `FACTORY_SCRIPTS` names `train.py`, so the scan still finds them (R12).
- **The scripts run on Windows.** Neither module imports a platform module at its top: `run_lock()`
  already takes the lock through `factory._try_lock()`. `test_windows.py` lists both (R12).
- **Nothing about a project or a workspace.** No new text names a host or a path. The test data is
  the existing neutral data, moved.

No invariant needs to change.

## Alternatives rejected

- **Keep `cmd_resolve()` in `landing.py`, or give it a third module.** It is the train's stack and
  reads and writes the train's state, so in `landing.py` it would reach back into the train for
  half its work. A third module would split the branch moves the train's docstring has to state
  across two files. Keeping it would only be right under the stricter reading of "commits" above.
- **Move only `landing.py`'s 125 lines of patch amending.** With the amend kept in `landing.py`
  (the intent's own constraint), that leaves about 20 lines of readers: a module whose docstring
  would claim the round's rules while about 700 lines of the round stay in `factory.py`.
- **Move `_amend_patch()` and the commit's patch reading into `patch_round.py`.** The intent's
  Problem lists `_amend_patch()` among what moves, but it runs `git commit --amend`, and its
  Constraints keep every commit in `landing.py`. The constraint wins. `_patch_item()`,
  `_patch_plan()`, `_patched_line()` and `_write_amended()` decide what that commit stages and says,
  so they stay beside it, at full depth.
- **Move the patch round's record readers (`patch_state()`, `patch_path()` and the rest) too.**
  Core's `patch_reading()` is pinned to `factory.patch_state()`, and the gate and `verdicts` read
  them. Moving them would rekey pins in core for no gain in the module's subject: run_state's 171 R7
  kept `verdicts`' records in `factory.py` for the same reason.
- **List `patch_round.py` in `[review] sensitive`.** It moves no branch and commits nothing, and
  listing it would turn about 700 light lines heavy (Design, *Review depth*).
- **Leave aliases in `landing.py` (`cmd_train = ...`) so old reaches keep working.** A stand-in set
  on the alias would miss the copy the code calls, and a test could pass on the wrong function. R7
  forbids it.
- **Move the train's constants into `factory.py`, as `parking.py`, `holding.py` and
  `machine_pool.py` did.** Those modules' constants stayed in `factory.py` because their pins
  compare `vars(factory)`. The train's pins already compare the module, and moving the constants
  would rekey them twice for nothing.
- **Bind the module under another name to dodge the `train` locals.** `train` reads plainly beside
  `landing`, `parking` and `holding`. Renaming three locals costs less than an odd module name.
- **The subtraction: remove code instead.** The train, its run loop, `resolve` and the patch round
  all run at every landing. Splitting `landing.py` further (the dispositions, the signals, the
  read-only list) is a later change of its own, not this one's scope.

## Verification

Run from the change's worktree:

```bash
./check.sh
```

Healthy output: ruff and the format check clean, pytest green with no test skipped or deselected
that isn't today, and `claude plugin validate --strict` passes.

```bash
uv run --group dev pytest -q tests/test_modules.py tests/test_round_gate.py tests/test_function_heat.py tests/test_factory_depth.py tests/test_git_reads.py
uv run --group dev pytest -q -m portable tests/test_windows.py tests/test_modules.py
```

Healthy output: every test passes, including the new ones named in R2–R8, R13 and R14.

```bash
wc -l plugins/factory/scripts/landing.py plugins/factory/scripts/train.py plugins/factory/scripts/patch_round.py plugins/factory/scripts/factory.py
uv run --quiet --script plugins/factory/scripts/factory.py train
```

Healthy output: `landing.py` under 4,000 lines, `train.py` over 1,500, `factory.py` about 700 lines
shorter than its base. `train` with no train under way prints the same JSON as on the base branch.

```bash
uv run --quiet --script plugins/factory/scripts/factory.py accept NNN
```

Healthy output: the three `checks.md` sections (R15–R17) pass.

The person's: watch the first train that lands after this change, which runs the moved loop from
the base branch for the first time. Each step should read and print as it did before, and the board
should show the train's card. Then read the next retrospective's function-heat rows: every moved
function shows one rewriting commit, this change's, which is expected and not a hotspot.

