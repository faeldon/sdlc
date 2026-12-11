---
id: 338
slug: holding-module
kind: spec
created: 2026-12-11
updated: 2026-12-11
---

# 338 — The factory's hold and wait code has its own module · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

1. **R1. The seam lives in `holding.py`.** `plugins/factory/scripts/holding.py` defines every name in a new `HOLDING_NAMES` set in `tests/test_modules.py`, and `factory.py` defines none of them. The set:
   - what a change waits on: `waits_on`, `dep_states`, `_change_trees`, `change_texts`;
   - the overlap measure: `named_paths`, `named_symbols`, `symbol_spans`, `_md_spans`, `_string_after`, `_code_spans`, `_hunks`, `overlap_of`, `_names_span`, `_tracked`;
   - the record and the question: `held`, `held_record`, `held_approves`, `held_question`, `wait_text`, `_measure_text`, `wait_lines`;
   - the release and the command: `release_state`, `spend_hold`, `hold_release`, `_pause`, `hold_wait`, `cmd_hold`, `set_depends`, `_id_key`.

   Check: `test_the_named_code_lives_in_its_module[holding]`, plus `test_the_hold_lives_in_holding`, which calls it by name. It fails if any of these is left in `factory.py` or is missing from `holding.py`.
2. **R2. The line between script and module holds.** `PAIRS` gains a `holding` entry, and every other factory pair lists `holding.py` among its siblings. Check: `test_the_line_between_script_and_module_holds[holding]` fails in either of two cases:
   - `factory.py` calls a function in `holding.py` that `HOLDING_NAMES` doesn't name;
   - `factory.py` keeps a function that only `holding.py` calls.
3. **R3. Some names stay in `factory.py`.** A new `HOLD_STAYS` set names them: `cli_hold`, `depends_ids`, `cmd_start`, `_start_out`, `run_digest`, `gate_dependents`, `build_preview`. Check: `test_the_hold_command_stays_a_factory_command` asserts three things:
   - `factory.py` defines every name in `HOLD_STAYS` and `holding.py` defines none;
   - `COMMANDS["hold"].run is factory.cli_hold`;
   - its help line and its arguments (`id`, `--on`, `--approves`, `--run`, `--release`, `--wait`) are as they are today, so the retrospective's `surface` (`COMMAND_RE`) still reads `hold`.
4. **R4. Every constant stays in `factory.py`.** That covers every constant, regex and path the moved code reads. Two checks:
   - `test_holding_defines_no_constant` asserts that the module's only top-level assignment is `factory = None`.
   - `test_the_hold_records_names_stay_pinned` asserts that `HELD`, `HELD_RE`, `APPROVES_RE` and `RELEASED_RE` are still among the names `test_every_shared_name_is_the_factorys` compares, so none of `factory_records.py`'s copies drops out of its pin.
5. **R5. Loaded by path and bound live.** `factory.py` loads `holding.py` by path once and binds it to a live view of its own names. The module reads nothing of `factory` while it loads, and never loads `sdlc.py`. Check: `holding.py` is added to each of these, and each fails without it:
   - `test_the_modules_are_loaded_by_path[holding]`
   - `test_the_modules_are_bound_live` (`factory.holding.factory.__dict__ is vars(factory)`)
   - `test_the_modules_read_nothing_while_loading[holding]`
   - `test_the_factory_never_loads_sdlc_py[holding.py]`
   - `FACTORY_SCRIPTS`, read by `test_every_host_command_gets_child_env`
6. **R6. Behaviour is unchanged.** `tests/test_factory.py` is renamed, with `git mv`, to `tests/test_holding.py`. In it, and in the hold's tests that stay in `tests/test_factory_seed.py`, `tests/test_land.py` and `tests/test_modules.py`, the only edits are a moved name now reached as `factory.holding.<name>`. That includes the stand-in for the pause, now `monkeypatch.setattr(factory.holding, "_pause", ...)`. No assertion changes. Check: every test in those four files passes. `tests/test_factory.py` no longer exists, so a second copy fails `test_the_hold_lives_in_holding`'s file check: it asserts `tests/test_factory.py` is gone and `tests/test_holding.py` exists.
7. **R7. The landing's release report reads the moved names.** `landing.py`'s `released_by()` reaches `_change_trees`, `held_record`, `dep_states`, `held_approves` and `release_state` as `factory.holding.<name>`. Check: `test_a_close_reports_the_holds_it_released` (in `tests/test_land.py`) passes unchanged. `test_the_line_between_script_and_module_holds[landing]` still passes.
8. **R8. The module's docstring is the hold's contract.** Check: `test_the_holding_docstring_holds_the_rules` asserts that, with whitespace folded, it names:
   - the record and its lines: `runs/held.md`, `depends_on:`, `HOLDS`, `APPROVES:`, `RUN:`, `SEEN:`, `RELEASED:`;
   - the commands: `hold --release`, `hold --wait`;
   - the hold rule and its readers: `same code`, `waits_on()`, `release_state()`;
   - `_binding_said()`'s `tests/test_modules.py` and `live view`.
9. **R9. The docs point to the module.** `AGENTS.md` and `plugins/factory/README.md` each name `holding.py`. Neither names a function it defines, except `waits_on()` and `spend_hold()`, which they name today. Check: `test_the_docs_point_to_the_holding_module`.
10. **R10. Windows and the heat indicator read the new file.** `tests/test_windows.py`'s `SCRIPTS` and `.sdlc/function-heat.py`'s `FILES` each name `plugins/factory/scripts/holding.py`. Check: the `SCRIPTS` completeness test (the glob at `tests/test_windows.py`:538) and `test_heat_reads_every_factory_module` each fail without it. `test_this_repos_rows_stay_under_the_evidence_limit` still passes.
11. **R11. The gate is green.** Check: `./check.sh` exits 0. That covers ruff (including `import keyword`, which `factory.py` no longer uses, being removed), the format check, the whole suite and `claude plugin validate --strict`.

## Design

**What I checked in the code (as of this checkout's `main`):**
- **`factory.py`:** 10,784 lines. The seam is in four places:
  - the wait's words: `_measure_text()` to `held_question()`, lines 1799–1910;
  - the hold's constants: lines 2010–2032;
  - the readers, the overlap measure, `waits_on()` and `release_state()`: lines 2035–2506;
  - the hold command: `_id_key()` to `cmd_hold()`, lines 6087–6309, with `cli_hold()` at 6312.
- **The overlap measure** (`named_paths()` through `_tracked()`) is called only from inside the seam. `ready`'s `overlaps` (`parking.py`:352) intersects path sets of its own, and the landing only reads `ready`'s result.
- **`depends_ids()`** is called from five places outside the seam: `gate_dependents()`, `missing_waits()`, `cmd_seed_start()`, `_start_out()` and `cmd_hold()`.
- **`landing.py`'s `released_by()`** (lines 2227–2254) reads `_change_trees`, `held_record`, `dep_states`, `held_approves`, `release_state` and `_start_out`.
- **No core file calls a factory function.** Core's copies (`factory_records.py`'s `HELD`, `HELD_RE`, `APPROVES_RE`, `RELEASED_RE`, `held()`, `held_approves()`) are pinned by tests that load `factory.py`.

**`holding.py`, following `parking.py`'s pattern.** In order, it holds:
- the module docstring;
- `from __future__ import annotations`, then `keyword`, `re`, `time` and `pathlib.Path`, with no platform-specific import;
- `factory = None`;
- the functions in R1, in the order they sit in `factory.py` today: the wait's words, the record readers, `depends_ids()`'s neighbours (`_change_trees()`, `dep_states()`), the overlap measure, `change_texts()`, `waits_on()`, `release_state()`, then `set_depends()`, `_id_key()`, `spend_hold()`, `hold_release()`, `_pause()`, `hold_wait()` and `cmd_hold()`.

Each function's body and docstring move as they are. The only edit inside them is how they reach names. A name that stays in `factory.py` is read as `factory.<name>` when the code runs, for example `factory.HELD`, `factory.HOLDS`, `factory.DIR_RE`, `factory._listed`, `factory.vouched`, `factory._start_out` and `factory.depends_ids`. A moved name is called bare. So:
- `hold_wait()` reads `factory.HOLD_WAIT`, `factory.HOLD_POLL` and `factory._start_out` at call time. The existing `monkeypatch.setattr(factory, "HOLD_WAIT", 0)` and the `_start_out` stand-in therefore still reach it.
- `held_record()` reads `factory.SINCE_RE`. `factory.py` binds that name twice (lines 2015 and 6607), and the later, dated form is the one in force at run time. That is what `held_record()` reads today, so behaviour is unchanged. Fixing the duplicate is not part of this change (see the questions below).

**The docstring** carries what the section comment at `factory.py`:2000–2006 says today, plus each rule a reviewer of a hold needs:
- what a change waits on: `depends_on:` and the open changes whose diffs touch a path it names;
- the hold rule: a hold comes first only for `depends_on`, the same code, or an unread path; the full wording stays in `waits_on()`'s docstring, where the build skill and the README point;
- `runs/held.md` and its lines (`HELD:`, `SINCE:`, `APPROVES:`, `RUN:`, `SEEN:`, `RELEASED:`), and that the records ledger vouches for an approving hold before it is written;
- where a hold may stand (`HOLDS`);
- what `hold --release` spends and when `release_state()` says a hold starts;
- what `hold --wait` reads and how long it waits;
- that `start` spends the yes before a stop's question;
- the line with `factory.py`: every constant stays there for the pinned copies, along with `depends_ids()` and the `hold` command's adapter;
- the binding: `factory.py` calls `holding.<name>`, its modules call `factory.holding.<name>`, and so do the tests.

**`factory.py`:**
- `_load_holding()` and `holding = _load_holding()` sit next to `_load_parking()`, with the same docstring shape. Nothing in `factory.py` needs `holding` while it loads.
- These callers now reach the module:
  - `_start_out()`: `holding.waits_on`, `holding.change_texts`, `holding.held_question`, `holding.held_approves`, `holding.release_state`
  - `cmd_start()`: `holding.spend_hold`
  - `build_preview()` and `seed_preview()`: `holding.wait_lines`
  - `cmd_seed_start()`: `holding.waits_on`, `holding.held_question`
  - `gate_dependents()`: `holding.held`
  - `cli_hold()`: `holding.cmd_hold`
- `import keyword` goes, because its one use moves.
- `_Names`' docstring adds `holding.py` to the modules it lists.
- The constants and their comments stay where they are. The section comment above them is cut to one line pointing to `holding.py`'s docstring.
- Nothing else in `factory.py` changes.

**`landing.py`:** only `released_by()` changes: five reads, from `factory.<name>` to `factory.holding.<name>`. Its docstring names functions, not files, so it stays as it is.

**Tests:**
- `git mv tests/test_factory.py tests/test_holding.py`. Its module docstring (291's) already describes it. Each moved name it reaches becomes `factory.holding.<name>`; names that stay (`cmd_start`, `run_digest`, `_run_fields`, `vouched`, `HOLD_POLL`, `HOLD_WAIT`, `_start_out`, `autopilot_running`, `_clock`) are untouched.
- The hold tests in other files stay where they are, because each tests its own file's behaviour. Their moved names change the same way:
  - `tests/test_factory_seed.py`: a seed opened with a hold;
  - `tests/test_land.py`: `land --close`'s `released`;
  - `tests/test_modules.py`: the pinned copies, `test_the_held_record_is_one_name` and `test_core_and_factory_agree_on_what_waits`.
- `tests/test_modules.py` also gets `HOLDING_PY`, `HOLDING_NAMES`, `HOLD_STAYS` and the R1–R5, R8 and R9 entries and tests, modelled on the parking ones.
- No helper in `tests/factory_helpers.py` moves.

**Docs:**
- `AGENTS.md`, in *The factory* paragraph, next to `parking.py`'s clause: what a build waits on and the hold live in `plugins/factory/scripts/holding.py`, its docstring their rules, loaded and bound as `landing.py` is.
- `plugins/factory/README.md`: a paragraph next to the parking one (line 1008) saying the same. Its line 52 ("the rule is `waits_on()`'s docstring") stays true.
- The build skill is not edited.

**Side files:** `tests/test_windows.py`'s `SCRIPTS` and `.sdlc/function-heat.py`'s `FILES` each gain the path. From the next retrospective on, the heat indicator reads the moved functions under `holding.py::<name>`. Against the last retrospective they will look new, which is expected and not a behaviour change.

**If R10's evidence-limit test fails:** adding a ninth file adds 24 rows to the heat output, and today's rows are already near `retro.EVIDENCE_LIMIT` (20,000). If `test_this_repos_rows_stay_under_the_evidence_limit` fails, the builder raises a blocking decision and doesn't lower `TOP` or raise the limit itself. Either one changes what the retrospective shows.

### Boundaries

- **Always:** move code as it is; reach a name across the line as `factory.<name>` or `holding.<name>`; keep `hold`'s CLI, its JSON output and every record it writes byte for byte the same.
- **Ask first:** any change to `TOP` or `EVIDENCE_LIMIT`; moving any name outside R1's list; editing a skill.
- **Never:**
  - fix or reword moved code (the duplicate `SINCE_RE` and `FENCE_RE` included);
  - move a constant;
  - leave a compatibility alias in `factory.py`;
  - change `sdlc.py`, `factory_records.py` or the board;
  - edit an assertion.

## Contracts touched

- **Modules loaded by path, never imported** (AGENTS.md, *Modules loaded by path* and *The factory*). `holding.py` is loaded with `spec_from_file_location` and bound to `_Names(globals())`, exactly like `parking.py`, with no `sys.path` edit and no import. R5 pins it.
- **`factory.py` never imports `sdlc.py`; core only reads the factory's files, through pinned copies.** Neither side changes how it reads the other. The pinned constants stay in `factory.py` (R4). The pin tests that call `held()`, `held_approves()` and `dep_states()` now reach them through `factory.holding`, comparing the same outputs.
- **`[review] sensitive` names `plugins/factory/scripts/landing.py`.** This change edits it (R7), so ship gives it the deep review, and autopilot would hold it anyway, since it touches the running plugin's own code (`own_paths()`). The edit is five attribute reads in one function. It doesn't move or loosen the landing.
- **The scripts run on Windows.** `holding.py` imports no platform-specific module at top level. Its two writes keep `newline="\n"`, and it starts no subprocess of its own (git goes through `factory._git` / `factory._git_z`, which apply `git_env()`). R10 adds it to the Windows checks.
- **Writes before a WAIT** (AGENTS.md names `cmd_start()` and `spend_hold()`). Unchanged: `start` still spends an approving hold before a stop's question, only outside autopilot. The sentence stays true, because the function keeps its name.
- **Two versions of the plugin's code in one run** (REVIEW.md). Each `factory.py` process loads `holding.py` from its own directory as it starts, as it does `parking.py`. A loop's steps are subprocesses that each load a matching pair, so no process holds an old `factory.py` with a new `holding.py`.
- **No literal paths or project names** (`test_nothing_local.py`). The tests and docs keep their neutral examples.

No invariant needs to change.

## Alternatives rejected

- **Keep the record readers, `dep_states()`, `_change_trees()` and `release_state()` in `factory.py`, so `landing.py` isn't touched.** Rejected: `release_state()` and the readers are 303's code, where most of the follow-ups landed. Leaving them out would split the seam across two files, which is what the change is meant to end. The cost on `landing.py` is five attribute reads.
- **Move the hold's constants and regexes into `holding.py`.** Rejected, for three reasons:
  - `test_every_shared_name_is_the_factorys` compares only names in `vars(factory)`, so a moved `HELD_RE` would quietly drop out of the pin on `factory_records.py`'s copy;
  - the tests patch `factory.HOLD_WAIT`;
  - `factory.py` binds `SINCE_RE` twice, so a copy in the module would read the other one and change behaviour.

  `parking.py` and `run_state.py` keep every constant in `factory.py` for the same reasons.
- **Move `depends_ids()`.** Rejected: it reads any intent's `depends_on:` and has five callers outside the seam (the gate queue, the seed path, `start`).
- **Move `cli_hold()` into the module.** Rejected: the command registry lives in `factory.py`, and the retrospective's `surface` reads `@command` names from that file as text. `park` and `ready` stayed for the same reason.
- **Leave aliases in `factory.py` (`held = holding.held`).** Rejected: that is a shim with no caller to serve, since core never imports `factory.py`. `test_the_named_code_lives_in_its_module` would also count it as `factory.py` still defining the name.
- **Split `test_factory.py`'s cases across several files, or keep its name.** Rejected: every case in it is 291's, 302's or 303's, and `test_factory.py` reads as the tests of all of `factory.py`. One rename keeps its blame and puts the hold's tests in one file.
- **Fix `SINCE_RE` and `FENCE_RE` being bound twice while the code is open.** Rejected: no refactor rides along with a pure move. It's raised below as a seed for the person.

## Verification

- `./check.sh`: ruff, the format check, the suite and `claude plugin validate --strict` all pass.
- `uv run --group dev pytest -q -n auto tests/test_holding.py tests/test_modules.py tests/test_factory_seed.py tests/test_land.py tests/test_windows.py tests/test_function_heat.py`: every test passes, with as many hold tests as before the rename (45 in `test_holding.py`).
- `uv run --group dev pytest -q -m portable`: passes, the new `holding` entries in `test_modules.py` and `test_windows.py` included.
- `git diff --find-renames --stat main`: shows `tests/test_factory.py => tests/test_holding.py` as a rename, not a delete and an add.
- `uv run --quiet --script plugins/factory/scripts/factory.py hold --help`: lists the same arguments and help lines as on `main`.
- `wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py`, run before and after. The builder records both counts in the change's notes (about 785 lines expected to move; `factory.py` was 10,784).
- **The person's read:**
  - The diff of the four test files changes only `factory.<name>` to `factory.holding.<name>` (and the one `monkeypatch.setattr` target), plus the new `test_modules.py` entries. No assertion line changes.
  - The diff of `landing.py` is confined to `released_by()`.
  - The moved functions' bodies are identical but for the `factory.` prefixes. `git diff --color-moved=dimmed-zebra main -- plugins/factory/scripts/` shows them as moved.

