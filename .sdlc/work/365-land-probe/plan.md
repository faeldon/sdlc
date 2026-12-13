---
id: 365
slug: land-probe
kind: plan
created: 2026-12-13
updated: 2026-12-13
---

# 365 — Let a host check a change before the landing's gate · plan

> Written by the builder after reading the code: what changes, in what order, what proves each
> requirement, and what a revert wouldn't undo.

## Files to change

- `plugins/factory/scripts/factory.py`: `DEFAULTS["land"]["probe"] = None`; `_land()` takes a
  non-blank string `probe`, warns on anything else (R1).
- `plugins/factory/scripts/landing.py`:
  - copies of `sdlc.py`'s `_fill()`, `_git_env()`, `_base_tree()`, `_remove_workspace()`,
    `_their_words()`, `_kill_group()` and `CASE_KILL_GRACE`, verbatim but for `factory.` on
    `git_env` (R12). New imports: `shutil`, `contextlib.suppress`.
  - `PROBE_TIMEOUT = 60`, `PROBE_RE`, `NO_PROBE_CHECKOUT`, and `run_probe(worktree, command)` in
    `_host_scope()`'s shape (R3–R6, R11), reusing `factory._base()`, `factory._git()`,
    `factory._sh()`, `factory.child_env()`.
  - `SIGNAL_KINDS` gains `probe` after `cases`; `land_signals()` gains `probe: bool = True` and
    adds the signal after `cases`, before `nits` (R7, R8).
  - `cmd_land_check()` adds `"probe": <text>` to an entry **only when it has a probe signal**, so
    with the key unset the JSON is what it was (R2; the spec's Design says `<text or None>`, which
    would add a key to every entry and break R2's byte-for-byte promise).
  - `_land_readiness()` passes `probe=(by == "auto")` (R7).
  - `land_shown()`: `  Host's probe: <text>`; `land_question()`: `its host probe's refusals
    approved as shown` after the cases clauses (R9).
- `plugins/factory/scripts/autopilot.py`: `land_batch()` holds a `probe` kind (R10).
- `plugins/factory/skills/land/SKILL.md`: the probe in Step 1's signal list, the clause in Step 2's
  fullest form (R9).
- `plugins/factory/README.md`: `# probe = "…"` in the `[land]` block, the probe in the landing
  section; `docs/REFERENCE.md`'s landing paragraph; `AGENTS.md`'s factory paragraph and `[cases]
  scope` sentence; landing.py's docstring list of host commands (R13).
- Tests: `tests/test_land.py` (R1–R9, R11), `tests/test_autopilot.py` (R10, and
  `test_every_signal_has_a_kind` given a probe so `probe` is reached),
  `tests/test_windows.py` (R12 pins), `tests/test_skills.py` (R9 skill clause),
  `tests/test_factory_docs.py` (R13), `tests/test_modules.py` (its registries: `_kill_group`'s
  `taskkill` a fixed tool in `OWN_ENV`; landing's `_base_tree`/`_git_env` copies in
  `GIT_OVERRIDES`, `GIT_ENV_GIVEN` and `GIT_PASSED`), `tests/test_train.py`
  (`test_landing_starts_git_only_through_its_runner` exempts the pinned `_git_env()`, which
  reads no memo and writes only a temp index), `tests/test_factory_loop.py` (the `[land]`
  default gains `probe: None`).

Departures found while building:
- The answer is read by a pure `probe_answer(code, stdout, stderr)`, so R5/R6's parsing tests are
  portable with no process; `run_probe()` takes `(worktree, command)`, the folder unused.
- `test_windows.py`'s import scan doesn't list `signal` (it exists on Windows), so R12's pin test
  checks that neither script imports `signal` at its top.
- Round 1 (C1, C4): `run_probe()` takes the base branch from the main checkout
  (`factory._base(factory.main_checkout(worktree))`), not `factory._base(worktree)` as the spec's
  Design said, so a change's own `[git] base` can't pick the tree its probe runs from.
- R2's "fixture" is the land-check JSON with the key unset, compared with a passing probe's, plus
  the pinned top-level keys and no `probe` key or kind in the entry.

## Work order

1. **Config.** `_land()` reads `probe`; test the base branch's wins over the change's, and
   `probe = 3` warns and runs nothing.
2. **The probe run.** Copies + `run_probe()`; pin tests; parametrised parsing tests (pass, refuse,
   trailing blanks, `\r\n`; non-zero exit, unknown last line, empty reason, no `{checkout}`,
   OSError, no merge base, no tree); timeout kills the group; no `sdlc-cases-*` left; checkouts'
   status and worktree list unchanged; the base branch's probe script wins; a path with a space;
   env carries no loop markers.
3. **Signals and land-check.** `SIGNAL_KINDS`, `land_signals()`, `cmd_land_check()`,
   `_land_readiness()`; tests: unset runs nothing and the entry keys are the pinned set; two changes
   probe twice with their own `{checkout}`; refusal keeps the batch and order, `clear` false;
   `--by auto` refused with the probe's words, `--by person` probes nothing.
4. **Question and shown.** `land_shown()`, `land_question()`, the skill text; tests.
5. **Autopilot.** `land_batch()` hold; test.
6. **Docs.** README, REFERENCE, AGENTS.md, docs test.

## Tests

- R1: `test_the_probe_is_the_base_branchs_alone`, `test_a_probe_that_isnt_a_command_warns_and_runs_nothing`.
- R2: `test_an_unset_probe_runs_nothing_and_land_check_reads_as_before` (run_probe stubbed to fail
  the test if called; entry and top-level keys pinned to the pre-change set).
- R3: `test_the_probe_runs_the_base_branchs_script`, `test_the_probe_leaves_no_tree_and_writes_no_checkout`.
- R4: `test_the_probe_gets_a_spaced_checkout_as_one_argument`, `test_a_probe_with_no_checkout_starts_nothing`.
- R5/R6: `test_the_probe_answer_is_read_from_its_last_line` (portable, parametrised),
  `test_a_probe_that_doesnt_answer_is_a_signal` (parametrised), `test_a_timed_out_probe_takes_its_children_with_it`.
- R7: `test_land_check_probes_each_change_once`, `test_land_by_auto_refuses_a_probe_refusal_and_person_probes_nothing`.
- R8: `test_a_probe_refusal_is_a_signal_only`.
- R9: `test_the_landing_shows_the_probe_and_its_clause`, `test_the_land_skill_names_the_probe_clause`.
- R10: `test_autopilot_holds_a_change_the_probe_flags`.
- R11: `test_the_probe_gets_no_loop_marker`.
- R12: `test_landing_s_base_tree_copies_are_sdlc_s` (existing import scan covers `signal`).
- R13: `test_the_docs_name_the_landing_probe`.
- R14: the factory's gate.

## Rollback

`git revert` undoes it all: the probe writes nothing outside a temp folder it removes, and the key
is read only from a host's `factory.toml`, which a host left setting `[land] probe` after a revert
gets the unknown-key warning `_land()` gives today. Nothing published or written elsewhere.
