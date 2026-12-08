---
id: 321
slug: fast-round-gate
kind: plan
created: 2026-12-08
updated: 2026-12-08
---

# 321 — A build round's gate runs only what the round's diff can affect · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/sdlc.py`: `CONFIG_KEYS["commands"]["round_check"] = None` (R1). The hand gate
  (`cmd_gate()`) is untouched: it keeps `cfg["commands"]["check"]` (R4).
- `plugins/factory/scripts/factory.py`:
  - `ROUND_ENV = ("SDLC_CHANGED", "SDLC_FORK")`, `CHANGED_MAX = 16384`, `SCOPE_RE`.
  - `_changed_with_fork()` returns `(fork, paths)`; `_changed_paths()` becomes its wrapper, so
    every landing, depth and autopilot caller is unchanged (R5).
  - `child_env()` strips `ROUND_ENV` beside the loops' markers (R5).
  - `_run_check()` gains `extra: dict | None`, merged over `child_env(jobs)` (the call stays
    one argument, as `test_every_host_command_gets_child_env` requires).
  - `_round_command()` (new, small): picks `round_check` or `check` for a round gate and gives
    `(command, scope, why, extra)` by R6's three fallbacks.
  - `cmd_gate()`: without `--land`, reads `_base_command(..., "round_check")` and uses
    `_round_command()`; the record gets `Scope: round` after `Command:` only for a round attempt;
    the JSON gains `scope` (and `why` on a fallback) (R2, R3, R6, R7).
  - `read_gate_file()` reads `scope` (`round`, else `full`) (R7).
- `scripts/factory_records.py`: `SCOPE_RE`; `read_gate_attempts()` reads `scope`;
  `pipeline_counts()` gives each gate's `scope`, `scoped` and `gate_ejections` (R7, R8).
- `scripts/retro.py`: `_gate_spreads()` adds `round_check`; `_pipeline()` adds `round_check`;
  the Speed text prints the round-check gates' line, the Quality text the misses' line (R8).
- `round-check.sh` (new): the repo's round check (R10).
- `.sdlc/round-tests.py` (new): the selector (R11, R12).
- `.sdlc/config.toml`: `round_check = "./round-check.sh"`; `[review] sensitive` adds
  `round-check.sh` and `.sdlc/round-tests.py` (R9).
- Docs: `docs/REFERENCE.md` (the `[commands]` block and *Three commands, three questions*),
  `plugins/factory/README.md` (the gate), `AGENTS.md` (the factory paragraph's `_run_check()`
  sentence), `.sdlc/SDLC.md` (*The gate and the slow gate*), `plugins/factory/skills/build/SKILL.md`
  (one clause on the gate, see Departures) (R13).
- Tests:
  - `tests/test_config_resolution.py`: `test_round_check_is_a_commands_key` (R1).
  - `tests/test_factory_gate.py`: the gate's tests (R2–R7).
  - `tests/test_hand_gate.py`: `test_check_and_the_hand_gate_stay_full`, and `SCOPE_RE` in
    `test_the_copies_are_the_factorys` (R4, R7).
  - `tests/test_retro.py`: the two miss tests (R8).
  - `tests/test_round_tests.py` (new): the selector, the script and this repo's config (R9–R11).
  - `tests/test_windows.py`: the selector joins `SCRIPTS` (R12).
  - `tests/test_modules.py`: `SCOPE_RE` joins `RECORD_NAMES`.
  - `tests/test_factory_docs.py`: `test_the_docs_name_round_check` (R13).

## Work order

1. **The key** (R1): the test, then `CONFIG_KEYS`. `test_every_key_has_a_reader` then needs a
   reader: the factory build skill's gate paragraph names `commands.round_check`.
2. **The env handoff** (R5): `child_env()` strips `ROUND_ENV`; `_run_check(extra=)`;
   `_changed_with_fork()`. Tested by a direct `_run_check` call and a stale value in `os.environ`.
3. **The round gate** (R2, R3, R6, R7 record side): `cmd_gate()` picks the command, writes
   `Scope: round`, emits `scope`/`why`; `read_gate_file()` reads it. The landing gate, `check` and
   the hand gate stay full (R4).
4. **The core copy and the figures** (R7 core, R8): `SCOPE_RE` and `scope` in
   `factory_records`; `pipeline_counts()`'s new fields; retro's spreads, `round_check` and text.
5. **The selector** (R11, R12): `.sdlc/round-tests.py`, test first on scratch repos, one rule a
   test.
6. **The script and config** (R9, R10): `round-check.sh` with fake `uv`/`claude`; this repo's
   config.
7. **Docs** (R13).

Each step ends green on its own named tests; nothing depends on a later step.

### The selector's reading of the spec's rules

- Script files are `.py` under `scripts/`, `plugins/factory/scripts/` and `.sdlc/` (the selector
  itself excepted, which widens). A `.py` anywhere else outside `tests/` is a doubt and widens.
- A top-level node's span is its decorators through its end, extended up over the comment lines
  directly above it, so a comment edited above a constant reads as that constant changed rather
  than a module-level change. A hunk line that is blank on its side counts nowhere.
- The name graph spans the scripts and the non-test Python under `tests/` (`conftest.py`,
  `factory_helpers.py`, `uv_run.py`, `train_driver.py`), so a test reaching `factory.cmd_gate`
  only through `_gate()` in the helpers is still selected. Only widening.
- Rule (c) matches the script's file name, or its stem as a whole word (`factory` for a test that
  gets `factory` from the helpers). Only widening.
- A test file's names are its `\w+` tokens, so "names it as a whole word" is a set lookup.

## Tests

- R1: `test_round_check_is_a_commands_key`.
- R2: `test_a_round_gate_runs_the_base_branchs_round_check`.
- R3: `test_without_round_check_the_round_gate_is_unchanged`,
  `test_round_check_alone_gates_nothing`, existing
  `test_the_record_is_the_factorys_shape_line_for_line` unedited.
- R4: `test_the_landing_gate_runs_the_full_check`, `test_check_and_the_hand_gate_stay_full`.
- R5: `test_the_round_check_is_told_its_paths_and_fork`,
  `test_no_other_command_sees_the_changed_paths`.
- R6: `test_a_round_gate_falls_back_to_the_full_check` (newline path, too long, no merge base).
- R7: `test_a_round_attempt_says_its_scope`, `test_the_copies_are_the_factorys` (extended).
- R8: `test_the_retro_counts_round_check_misses`, `test_round_check_misses_need_a_scoped_change`.
- R9: `test_this_repo_sets_and_guards_its_round_check`.
- R10: `test_round_check_delegates_without_its_inputs`, `test_round_check_runs_its_steps_in_order`.
- R11 a–h: the eight named tests in `tests/test_round_tests.py`.
- R12: the existing Windows tests over `SCRIPTS`, the selector added.
- R13: `test_the_docs_name_round_check`.
- The 60 s target: Verification, by the person.

## Rollback

`git revert` undoes all of it. Nothing outside the repo is written: the records a round check
leaves (`Scope: round` lines) stay readable after a revert, since an older reader ignores the
line. A host that set `round_check` gets an unknown-key warning after a revert, and its rounds
run `check` again.

## Departures from the spec

- `plugins/factory/skills/build/SKILL.md` gains one clause naming `commands.round_check` in its
  gate paragraph: `test_every_key_has_a_reader` fails on a key no command or skill reads, and
  only `factory.py` reads this one, which the scan doesn't cover. No `allowed-tools` change, and
  no skill runs it (raised as a default).
- **The caller graph reads references by scope** (raised as a default). The design's step 4 takes
  every `ast.Name` and `.attr` in a body as an edge, and step 5 matches every closure name as a
  word of a test's text. Built that way, a round touching `factory.py` or `factory_records.py`
  picked all 73 test files: locals named `state` or `main`, and the word "main" (the branch) in
  test strings, matched `board.state()` and `sdlc.main()`. As built:
  - an edge is a module-level name a definition reads (`symtable`'s globals, plus its decorators'
    and defaults' names) or an attribute of one (`sdlc.<name>`), never a local sharing the name;
  - a test runs when its text names a directly changed definition as a whole word (the spec's
    rule), or when it reads a caller the same scope-aware way or asks for it as a fixture.
  - an attribute counts anywhere in a chain rooted at a module-level name
    (`sdlc.factory_records.pipeline_counts`, `sdlc.closing.cmd_close`), round 1's review;
  - a caller registered `@command("<name>")`, which `main()` reaches only by argv, also runs each
    test holding `"<name>"` quoted, round 1's review.
  On this change's own diff that picks 66 of 73 for `factory_records.py`, 67 for `factory.py`
  and 32 for `retro.py`; 20 of those are rule (e)'s, which holds as specified.
  `test_a_local_sharing_a_name_is_no_reference`,
  `test_a_caller_through_a_chain_is_found_to_a_fixed_point` and
  `test_a_command_run_through_main_is_found_by_its_name` pin it.
- `run_digest()` takes the base branch's `round_check` when it is set (a nit from round 1's
  review), so a held build's approval goes stale when its round gate's command changes; unset,
  the digest is what it was.
- The factory's agents (`builder.md`, `arbiter.md` and the seven reviewers) and REFERENCE.md's
  `SDLC_CPUS` and `gate_fail` text now say a round's gate may be `round_check`, marked
  `Scope: round`, and the landing's is always `check` (round 1's review).
- `tests/test_modules.py`'s `_given_child_env()` also reads `env={**child_env(jobs), **extra}`
  (its first unpacked entry), so `_run_check()` can merge `ROUND_ENV` while the one-argument
  share check still holds. `SCOPE_RE` joins `RECORD_NAMES`, and the gate readers' parity test
  compares `scope` over a record with a `Scope:` line.
- `.sdlc/setup.json` is re-recorded (`sdlc.py record`): the new key is drift until it is.
