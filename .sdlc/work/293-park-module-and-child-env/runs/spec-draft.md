---
id: 293
slug: park-module-and-child-env
kind: spec
created: 2026-12-07
updated: 2026-12-07
---

# 293 — The factory's park and readiness code has a module of its own, and every host command it starts gets an explicit env · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

What this design takes as given, each checked in this checkout:

- `factory.py` loads `evidence.py`, `landing.py`, `run_state.py` and `autopilot.py` by path. It binds each one's `factory` to `_Names(globals())`.
- `tests/test_modules.py` enforces where the line between script and module falls (`PAIRS`, `test_the_line_between_script_and_module_holds`). A function the module calls that nothing else in the script calls must move. A module function the script calls must be a named entry.
- `test_every_shared_name_is_the_factorys` pins `factory_records.py`'s copies (`PARKED`, `PARKED_RE`, `RESOURCE_RE` … `NOTE_RE`) against `factory.py`'s *globals*, by name.
- Exactly four call sites run a host's command, each through `_sh(...)`: `_run_check`, `_run_setup`, `_serve` (the one `Popen`) and `shots`. One runs `claude`: `_claude`. Every other `subprocess.run`/`Popen` in `factory.py`, `landing.py`, `autopilot.py`, `run_state.py` and `evidence.py` is one of the following:
  - a `git` call whose argv is a list literal starting `"git"`;
  - a fixed tool: `memory_pressure`'s `sysctl` or `_stop`'s `taskkill`;
  - the plugin's own `sdlc.py` (`_sdlc`, with its own `UNSET_FOR_SDLC` env);
  - a loop's own `factory.py` child (`autopilot.run_step`, `landing._run_one`, `landing._run_group`), whose env carries a marker on purpose.
- `docs/REFERENCE.md` (*The machine's share*) promises that only the check, the build and agent sessions get `SDLC_CPUS`. Nothing else the plugin runs is given it.

R1. A new module, `plugins/factory/scripts/parking.py`, defines the park's and readiness's named entries, and `factory.py` defines none of them:
- the park: `_park`, `busy_of`, `busy_line`, `park_fields`, `park_text`, `read_park`, `capped_park`, `park_now`, `_gate_busy`, `cmd_park`;
- readiness: `cmd_ready`, `ready`.

Check: a `PARKING_NAMES` set in `tests/test_modules.py` and a `parking` param on `test_the_named_code_lives_in_its_module`, plus a new `test_the_park_and_readiness_live_in_parking`. Either fails while `factory.py` still defines one of these names or `parking.py` lacks one.

R2. `factory.py` loads `parking.py` by path, exactly once, through a `_load_parking()` beside `_load_run_state()`. It binds the module's `factory` to a live view of its globals. The module reads nothing of `factory` while it loads, and never imports or loads `sdlc.py`.

Check: a `parking` param on `test_the_modules_are_loaded_by_path`, `test_the_modules_read_nothing_while_loading` and `test_the_factory_never_loads_sdlc_py`, and a `factory.parking.factory.__dict__ is vars(factory)` line in `test_the_modules_are_bound_live`.

R3. The line between script and module holds both ways:
- `factory.py` calls only R1's named entries in `parking`;
- a function nothing calls but code in `parking.py` lives there (today that moves `_until`, `_pause` and `_waits`);
- a function that `parking.py` and another bound module both call stays in `factory.py` (for example `_stamp_time`, which `run_state.py` also calls).

Check: a `parking` row in `PAIRS` with `[LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY]` as siblings, and `PARKING_PY` added to the sibling list of every existing `factory.py` row. Without those siblings, `test_the_line_between_script_and_module_holds` fails.

R4. `parking.py` defines no constant: its one top-level assignment is `factory = None`. Every constant, regex and path the park reads stays in `factory.py`: `PARKED` and its regexes, `PARK_MINUTES`, `PARK_POLL`, `BUSY_RE`, `BUSY_CUT`, `CONTROL_RE`, `UNTIL_RE`, `STAMP_FORMAT`, `SLOT_BUSY`, `MEMORY_BUSY`. So `factory_records.py`'s copies stay pinned by name.

Check: a new `test_parking_defines_no_constant`, which fails on any other top-level assignment. A new `test_the_park_records_names_stay_pinned` asserts that `PARKED`, `PARKED_RE`, `RESOURCE_RE`, `HOLDER_RE`, `RETRY_RE`, `DEADLINE_RE`, `ATTEMPTS_RE` and `NOTE_RE` are among the names `test_every_shared_name_is_the_factorys` compares. It fails if one leaves `factory.py`'s globals.

R5. The `park` and `ready` commands keep their adapters in `factory.py`'s registry: `cli_park` and `cli_ready`, each a one-line `@command` call into `parking.cmd_park` or `parking.cmd_ready`. Their names, arguments and help lines are unchanged, so the retrospective's `surface`, which reads `@command` names from `factory.py` as text, still finds both.

Check: a new `test_park_and_ready_stay_factory_commands` asserts that `factory.py` defines `cli_park` and `cli_ready` and that `"park"` and `"ready"` are in `factory.COMMANDS` with their arguments. It fails if either adapter moves.

R6. Every behaviour is unchanged: the same `runs/parked.md` text, the same refusals in the same words, the same `ready` JSON and order, and the same `start`, `verdicts`, `gate`, `check` and landing fields. Existing tests reach a moved name as `factory.parking.<name>`. A stand-in on `factory._clock` still reaches the park, because `parking.py` reads `factory._clock()`. `_pause`'s stand-in moves to `factory.parking._pause`.

Check: the existing tests, each passing unchanged in what it asserts:
- `tests/test_factory_park.py`, whole;
- `test_factory_gate.py` (`cmd_ready`) and `test_factory_decisions.py` (`cmd_ready`);
- `test_autopilot.py` (`ready`) and `test_train.py` (`ready`);
- `test_board.py` (`park_text`) and `test_land.py` (`PARKED`);
- `test_hand_gate.py::test_the_park_deadline_is_read_as_the_factory_does`;
- `test_modules.py`'s three park pins.

R7. No test is removed, skipped or renamed. The diff of `tests/` against the base branch deletes no `def test_` line that it doesn't add back under the same name. It adds no `pytest.mark.skip`, `skipif` or `xfail`.

Check: the two commands under Verification, each printing nothing.

R8. One helper in `factory.py`, `child_env(jobs: int | None = None) -> dict[str, str]`, builds the environment for every host command and agent session the factory starts:
- it starts from this process's `os.environ`, with `AUTOPILOT_RUN_ENV` and `landing.TRAIN_RUN_ENV` removed even if they are set there;
- when `jobs` is given, it sets `SDLC_CPUS` to `cpu_share(jobs)`, over any value already set;
- with no `jobs`, it leaves `SDLC_CPUS` as this process has it, neither set nor removed.

`share_env()` and `agent_env()` are gone. `factory.py` and its modules define neither.

Check: a new `test_child_env_drops_the_markers_and_sets_the_share` in `tests/test_autopilot.py`, beside the `take_markers` tests. It sets both markers and an `SDLC_CPUS` in a monkeypatched `os.environ` and asserts all three rules. A new `test_one_env_builder` in `tests/test_modules.py` fails while `factory.py` or a bound module defines `share_env` or `agent_env`. The existing `test_take_markers_moves_both_markers_out_of_the_env` keeps its name and asserts the same through `child_env`.

R9. Each of the six children passes `env=child_env(...)`:
- `_run_check` (the check, and the build for `gate --land --build`) and `_claude` (`claude`) pass the base branch's `gate_jobs`;
- `_run_setup` (`[commands] worktree_setup`), `_serve` (`[ui] serve`) and `shots` (`[ui] shoot`) pass no `jobs`.

Check: a new `test_every_host_command_gets_child_env` in `tests/test_modules.py` walks the AST of `factory.py`, `landing.py`, `autopilot.py`, `run_state.py`, `evidence.py` and `parking.py`. It looks at every `subprocess.run` and `subprocess.Popen` call. The test fails on any call that is none of these:
- (a) a git call, its first argument a list literal starting `"git"`;
- (b) inside one of the named functions `memory_pressure`, `_stop`, `_sdlc`, `run_step`, `_run_one` or `_run_group`;
- (c) a call passing `env=` whose value is a call to `child_env` (or `factory.child_env` in a module).

It also asserts that the four `_sh(...)` sites and `_claude` take branch (c). A fifth host command added without the helper fails it.

R10. A host command never sees a loop's marker, even when one is set in this process's environment, and the setup and the UI commands are still given no `SDLC_CPUS` of the script's.

Check: a new `test_setup_sees_no_marker_and_no_share` in `tests/test_factory_seed.py` (or wherever `_run_setup` is tested; the plan names the file). It monkeypatches `AUTOPILOT_RUN_ENV` into `os.environ` with `SDLC_CPUS` unset. It runs `_run_setup` with a command printing `${<marker>-unset}` and `${SDLC_CPUS-unset}`, and asserts both print `unset`. A new `test_check_sees_no_marker` runs `_run_check` with the same marker set and asserts the command sees no marker and does see `SDLC_CPUS`.

R11. `parking.py`'s docstring is the contract for parking and for `ready`. It states the following:
- the host's busy answer: `[park] exit`, the `SDLC-BUSY-RESOURCE`, `SDLC-BUSY-HOLDER` and `SDLC-BUSY-UNTIL` lines, how they are cleaned, and the cut;
- the park in `runs/parked.md`, vouched before it is written;
- the retry;
- the deadline the base branch caps, which a re-park keeps;
- what ends a park: a non-busy attempt, `park --clear` past the deadline;
- `park --wait`'s bound;
- what a slot or memory wait parks on;
- that a landing's busy gate stops the train rather than parking;
- what `ready` lists (a change at `stage: test` or `shipped` with a decision) and its order (`depends_on:` first, then by id, overlaps named).

It also states the line to `factory.py`, as `run_state.py`'s docstring does.

Check: a new `test_the_parking_docstring_holds_the_rules`. It fails while the docstring lacks any of: `[park] exit`, `SDLC-BUSY-RESOURCE`, `SDLC-BUSY-UNTIL`, `runs/parked.md`, `deadline`, `retry`, `park --wait`, `park --clear`, `stage: test`, `depends_on:`.

R12. `plugins/factory/README.md` and `AGENTS.md` both name `parking.py` and `child_env()`, and name no function `parking.py` defines in the `name()` form.
- The README's *Mechanism* gets a paragraph like the evidence one: the park and `ready` live in `scripts/parking.py`, loaded and bound the same way, and its docstring is the park's rules.
- The README's *Parked on a host resource* bullet keeps what a host sets and prints, and points to that docstring for the rest.
- AGENTS.md's factory paragraph says every host command and agent session the factory starts gets its environment from `child_env()`.

Check: a new `test_the_docs_point_to_the_parking_module`, built like `test_the_docs_point_to_the_evidence_module`.

R13. `tests/test_windows.py`'s `SCRIPTS` lists `parking.py`, so the Windows rules cover it: `encoding="utf-8"` on every text-mode `subprocess.run`, `newline="\n"` on every text write, no top-level `fcntl`/`msvcrt` import.

Check: the existing Windows-rule tests over `SCRIPTS`, plus a new `test_every_factory_module_is_a_windows_script`. That test asserts `parking.py` is in `SCRIPTS` and fails while it isn't.

## Design

**The module.** `parking.py` follows `run_state.py`'s shape:
- a module docstring that is the contract (R11), then `from __future__ import annotations`, the stdlib imports it needs (`re`, `sys`, `datetime`/`timedelta`, `Path`), and `factory = None`;
- function bodies moved verbatim from `factory.py`, with every reference to a name that stays in `factory.py` written `factory.<name>`. Those names include `emit`, `find_change`, `load_config`, `vouched`, `_vouch`, `_clock`, `_stamp_time`, `_stamp_of`, `_placeholders`, `_defused`, `DEFAULTS`, `_base_factory`, `PARKED`, the regexes, `PARK_MINUTES`, `PARK_POLL`, `worktrees`, `work_rel`, `DIR_RE`, `frontmatter`, `read_decision`, `run_cost`, `_changed_paths`, `_base`, `names_change` and `run_state`.

Moved functions call each other bare, inside the module. `cmd_park`'s final reading becomes `factory.run_state.loop_state(...)`.

**What moves, and why each.** The functions move for two reasons:
- The named entries (R1) are the intent's list, minus the two adapters, plus `busy_of`, `busy_line` and `_gate_busy`: the busy answer and the park's writer, which the docstring's contract covers.
- `_until`, `_pause` and `_waits` move because R3's rule moves them: only moved code calls them.

`read_park`, `park_text` and `capped_park` move too. Under R3's rule `park_text` must move, since only `_gate_busy` calls it, and splitting the record's writer from its reader would be worse than moving all three. `run_state.py` then reaches them as `factory.parking.read_park` and `factory.parking.capped_park`. The pins in `tests/test_modules.py` load `factory.py` and call `factory.parking.read_park` and the rest: same comparisons, new path.

**What stays, and why each.**
- Every constant stays (R4). `test_every_shared_name_is_the_factorys` pins `factory_records.py` against `factory.py`'s globals by name, so a constant that moved would quietly drop out of that pin. AGENTS.md's "core's copies … under `factory.py`'s names" stays true.
- `_clock` and `_stamp_time` stay because `run_state.py` reads them, and `_stamp_of` because `factory.py` still calls it elsewhere. Tests that stand in on `factory._clock` still reach the park.
- `cli_park` and `cli_ready` stay (R5). The registry is `factory.py`'s: `@command` evaluated in a module would read `factory` while loading, which `test_the_modules_read_nothing_while_loading` forbids. The retrospective's `surface` also reads `@command` names from `factory.py`'s text.

**Callers in `factory.py`.**
- `load_config` calls `parking._park(root)`.
- `start` calls `parking.park_now(...)`.
- `cmd_check` calls `parking.busy_of` and `parking.busy_line`.
- `cmd_gate` calls `parking.busy_of` and `parking._gate_busy`.
- The adapters call `parking.cmd_park` and `parking.cmd_ready`.

`landing.py`'s two `factory.ready(...)` calls become `factory.parking.ready(...)`. Every one of these runs after `factory.py` finishes loading, so loading `parking` at the bottom, beside the other loaders, is safe.

**The env helper.** `child_env(jobs=None)` sits where `share_env` was, beside `cpu_share` and `SDLC_CPUS`. It builds a dict from `os.environ`, drops `AUTOPILOT_RUN_ENV` and `landing.TRAIN_RUN_ENV`, and sets `SDLC_CPUS` only when `jobs` is given (R8). The call sites:
- `_run_check`: `env=child_env(jobs)`. Same as today, plus the marker drop, which `take_markers()` already makes true in a real run.
- `_claude`: `env=child_env(load_config(cwd)[0]["gate_jobs"])`. Exactly what `agent_env(cwd)` returned.
- `_run_setup`, `_serve`, `shots`: `env=child_env()`. In a real run this is the environment they inherit today, since `main()` has already taken the markers, and still without a script-set `SDLC_CPUS`, so REFERENCE.md's promise holds.

`take_markers()` stays as it is. It still guards what `child_env` doesn't reach: git hooks, `sdlc.py`, and anything a future in-process caller inherits. `loop_env()`, `landing._run_env()` and `autopilot._env()` stay the loops' own builders for their own children.

**Docstrings and comments that name the old helpers.** `_run_check`'s docstring and `agent_env`'s mentions are updated. The comment above `SDLC_CPUS` names `child_env()`. `run_state.py`'s and `landing.py`'s docstrings say `parking` where they mention the park's code moving.

**Edge cases.**
- A `runs/parked.md` that won't read, or isn't vouched: unchanged, the same code moved.
- `ready` with no base branch: unchanged (`paths` empty).
- An env with neither marker set: `child_env` adds and removes nothing but `SDLC_CPUS`'s share.

## Contracts touched

- **Modules loaded by path, bound live** (AGENTS.md, *Modules loaded by path* and the factory paragraph). `parking.py` is loaded by `spec_from_file_location`, never imported, and bound as `factory` to `_Names(globals())`, as `landing.py`, `run_state.py`, `autopilot.py` and `evidence.py` are (R2). AGENTS.md's factory paragraph gets one line naming it beside `evidence.py` (R12).
- **`factory.py` never imports `sdlc.py`.** `parking.py` neither imports nor loads it (R2).
- **Core's copies of a run's records live in `factory_records.py`, under `factory.py`'s names, pinned.** Every constant stays in `factory.py` (R4). The three function pins call the same code at its new path, and a new test guards against the name pins quietly shrinking.
- **The loops' markers: `take_markers()`, and "only `loop_env()` gives them back".** Unchanged and kept. `child_env()` adds an explicit drop at each host and agent call. It never puts a marker back.
- **`SDLC_CPUS`** (REFERENCE.md, *The machine's share*). "Nothing else the plugin runs … is given it" stays true: setup, serve and shoot get `child_env()` with no `jobs` (R9, R10).
- **"`factory.py gate` and `check`, through one function (`_run_check()`), the only places it runs a host's command … but for `open-seed`'s `_run_setup()`".** Still true of what it says. `_run_check` keeps running the check and the build, and `_run_setup` stays `open-seed`'s alone, never under autopilot. The env is the only thing shared. `[ui]`'s serve and shoot already run outside that sentence (`shots`, behind a UI review), unchanged here.
- **The retrospective's `surface` reads `factory.py`'s `@command` names as text.** The adapters stay (R5).
- **Windows** (`tests/test_windows.py`). The moved code keeps `encoding="utf-8"` and `newline="\n"`, and the module joins `SCRIPTS` (R13).
- **`[review] sensitive`.** It names `landing.py` and `autopilot.py`, not this module. Nothing here changes `.sdlc/config.toml`.

No invariant needs to change.

## Alternatives rejected

- **Move the park's constants with its functions, as `evidence.py` holds its own.** `test_every_shared_name_is_the_factorys` compares only names in both `factory_records.py` and `factory.py`. A moved `PARKED_RE` would drop out of the pin and the test would stay green. `run_state.py` keeps no constant for the same reason (171 R4).
- **Keep `read_park`, `park_text` and `capped_park` in `factory.py`, as `verdicts`' record writers stayed (171 R7).** R3's rule moves `park_text`, which only `_gate_busy` calls. Keeping the reader while the writer moved splits one record's shape across two files. The pins still compare the same code.
- **Call the module `park.py`, bound as `park`.** `park` is a local name in a dozen functions in `factory.py` and `run_state.py`, which would shadow the module global. `factory_records.py` also defines a function `park`.
- **Move `cli_park` and `cli_ready` too.** `@command` would read `factory` at load, which the modules may not do, and the retrospective's `surface` finds commands in `factory.py`'s text.
- **One runner, `_host_run(argv, …)`, wrapping `subprocess` for all five.** The sites differ in everything but the env: capture or pass-through, three timeouts, and `Popen` with a process group for the server. A runner would grow a flag for each. The env is the part that went wrong twice (F1, F9), so the helper owns exactly that.
- **Route git calls, `sdlc.py` and the loops' children through `child_env()` too.** The loops' children must carry their marker (`loop_env()`). `sdlc.py` has its own `UNSET_FOR_SDLC` env. Git's hooks are covered by `take_markers()`, and some forty git calls are outside the intent's list.
- **Drop `take_markers()` now that `child_env()` strips the markers.** It is still the only guard for git hooks and `sdlc.py`, and the `--by autopilot` refusal reads it.
- **Give setup, serve and shoot `SDLC_CPUS` too, for one uniform env.** That breaks REFERENCE.md's promise, and the intent wants behaviour unchanged.
- **Add `parking.py` to `[review] sensitive`.** Not asked for, and the config is the base branch's to change.

## Verification

Run from the change's worktree:

```sh
./check.sh
```

Healthy: ruff, the formatter check and `claude plugin validate --strict` pass, and pytest reports no failures, with a test count no lower than the base branch's.

The new and changed tests, quickly:

```sh
uv run --group dev pytest -q -n auto tests/test_modules.py tests/test_factory_park.py tests/test_windows.py tests/test_autopilot.py -k "parking or park or child_env or env or windows or ready or markers"
```

Healthy: all pass, including the `parking` params of `test_the_named_code_lives_in_its_module`, `test_the_line_between_script_and_module_holds`, `test_the_modules_are_loaded_by_path`, `test_the_modules_read_nothing_while_loading` and `test_the_factory_never_loads_sdlc_py`.

R7's two commands, each printing nothing. `<base>` is the base branch `sdlc.py config` names:

```sh
git diff <base>...HEAD -- tests/ | grep -E '^-\s*def test_' | sed -E 's/^-\s*def (test_[A-Za-z0-9_]+).*/\1/' | while read t; do git diff <base>...HEAD -- tests/ | grep -qE "^\+\s*def $t\(" || echo "$t"; done
git diff <base>...HEAD -- tests/ | grep -E '^\+.*pytest\.mark\.(skip|skipif|xfail)'
```

That `factory.py` shrank and the module holds the code:

```sh
wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/parking.py
```

Healthy: `factory.py` is a few hundred lines shorter than 9,649, and `parking.py` holds the difference.

Optional, the person's, in a host repo with the factory installed: `uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py ready` and `… park NNN --wait` print what they printed before the change. The suite already covers both, so neither is a requirement.

Boundaries:
- **Always:** move code verbatim; keep every command's name, arguments, output and refusals; keep every constant in `factory.py`; route every host command and `claude` through `child_env()`.
- **Ask first:** any change to what a command prints or refuses, to `[review] sensitive`, or to which commands get `SDLC_CPUS`; routing git, `sdlc.py` or the loops' children through `child_env()`.
- **Never:** remove `take_markers()`, give a loop's marker to a host command or an agent, remove or rename a test, or edit `factory_records.py`'s copies.

