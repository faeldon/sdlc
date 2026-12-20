---
id: 495
slug: one-record-reader
kind: spec
created: 2026-12-20
updated: 2026-12-20
---

# 495 — One reader of a factory run's records, loaded by both scripts, in place of pinned copies · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

These are facts I checked in the code before designing:

- `scripts/factory_records.py` is loaded once, by `sdlc.py` (`_load_factory_records()`), with nothing bound into it. The board, close and retro reach it as `sdlc.factory_records`.
- It imports only the standard library.
- `sdlc_path()` in `factory.py` already finds the `sdlc` of the factory's own version, in both the clone read in place and the marketplace cache. It refuses any other version.
- Autopilot's `code_changed()` already watches `sdlc`'s `scripts/` (`SDLC_OWN`).
- The copies of the same name in `factory.py` that I compared are identical apart from their docstrings (`read_step()` for one).
- A few names are shared but mean different things, or take different arguments: `landing.py`'s `resolved_files(folder)`, `shown_items(folder)`, `look_mark(change, ident)` and `gate_kind(root, folder)`, and `parking.py`'s `capped_park(park, cfg)`.

1. R1. `scripts/factory_records.py` becomes `scripts/run_records.py` by a git rename, so `git log --follow` keeps its history. The name `factory_records` is gone from the code, the tests and the docs a person reads now. History keeps it: everything under `.sdlc/` (the retrospectives, the register, the direction doc) and the recorded fixtures under `tests/fixtures/`. Check: `checks.md` § *The old name is gone*, which runs `git grep -n factory_records -- scripts plugins tests ':!tests/fixtures' docs AGENTS.md README.md` and exits 0 only when that prints nothing.
2. R2. `run_records.py` stays pure, as the module is today:
   - no subprocess, no git;
   - no import or name of `sdlc`;
   - no load of anything;
   - nothing done at load but defining names;
   - nothing bound into it by either script.

   Check: `test_run_records_is_pure_and_loaded_twice` in `tests/test_modules.py` (today's `test_factory_records_is_pure_and_loaded_once`, renamed and widened). It fails on any of those, and on an attribute of either loaded copy that the file doesn't define.
3. R3. Exactly two scripts load the module, each once, by path, and each binds it as `run_records`:
   - `sdlc.py`, from its own `scripts/` folder;
   - `factory.py`, from the folder of the `sdlc.py` that `sdlc_path()` names.

   No other file in `scripts/`, `scripts/trackers/` or `plugins/factory/scripts/` loads it. Check: the same test. It reads the `spec_from_file_location` sites in the source. It also asserts that in this clone `sdlc.run_records.__file__` and `factory.run_records.__file__` are the same file, and that this file is `sdlc_path()[0].parent / "run_records.py"`.
4. R4. When `sdlc_path()` refuses, `factory.py` runs no command. It exits 1 before it parses its arguments, and prints one line on stderr that holds `sdlc_path()`'s reason. Check: `test_the_factory_refuses_without_its_own_sdlc`, marked `portable`. It copies `plugins/factory/` alone into a temp folder and runs that copy's `factory.py config` with the test's interpreter. It fails unless the exit is 1 and stderr holds `no sdlc` and the factory's version from its manifest.
5. R5. No top-level name is defined both in `run_records.py` and in any of `factory.py`, `landing.py`, `run_state.py`, `autopilot.py`, `evidence.py`, `parking.py` or `holding.py`.
   - "Defined" means a `def`, a `class` or an assignment target; imports don't count.
   - The only exceptions are the pairs listed in `KEPT_APART` in `tests/test_modules.py`, each with a comment saying how the two differ.

   Check: `test_no_record_reader_is_defined_twice`. It fails on:
   - an unlisted name defined on both sides;
   - a listed pair whose two definitions compare equal as ASTs once docstrings are dropped;
   - a listed pair that one side no longer defines.

   It is shown first to catch a sample source that defines a module name.
6. R6. Every name read through a binding exists where it is read:
   - each `run_records.<name>`, `sdlc.run_records.<name>` and `factory.run_records.<name>` in the scripts names a top-level definition in `run_records.py`;
   - each `factory.<name>` in the factory's bound modules (`landing.py`, `run_state.py`, `autopilot.py`, `evidence.py`, `parking.py`, `holding.py`) names a top-level definition or binding in `factory.py`.

   So a moved name still read by its old path fails the gate, not a run. Check: `test_every_bound_record_name_exists`, shown first to catch a made-up name in a sample source.
7. R7. The tests that pinned a copy to its original are gone, because R5 does their job now: `test_every_shared_name_is_the_factorys`, `test_the_park_records_names_stay_pinned`, `test_the_hold_records_names_stay_pinned`, `test_the_stall_records_names_stay_pinned`, `test_the_machine_records_names_stay_pinned` and `test_the_ready_wait_records_names_stay_pinned`. Check: `checks.md` § *The copy pins are gone*, which exits 0 only when `git grep -n -E` over `tests/` for those six names prints nothing.
8. R8. Every reader reads the same fields as today: `status`, the board, the hand gate, close's measure step, the retrospective's `autonomy` and `spec`, and every `factory.py` command. That includes run folders written before this change, since no record's format changes. Check: the suites that cover these readers pass in `./check.sh`: `tests/test_status.py`, `test_board.py`, `test_hand_gate.py`, `test_stalled.py`, `test_metrics.py`, `test_retro.py`, `test_records_ledger.py`, `test_gate_queue.py`, `test_machine.py`, `test_holding.py`, `test_factory_*.py`, `test_land.py`, `test_train.py` and `test_autopilot.py`. Each fails if a reader's fields change.
9. R9. The docstrings say where the one reader lives:
   - `run_records.py`'s docstring says it is the one reader of a run's records; `sdlc.py` loads it from beside it and `factory.py` through `sdlc_path()`; it holds no copy; core's own rules over the fields stay in `sdlc.py`; and same-named pairs listed in `KEPT_APART` stay apart until a change means to merge them.
   - `factory.py`'s docstring says every run loads it through `sdlc_path()`.
   - No comment or docstring in `plugins/factory/scripts/` says that the module keeps a copy of a factory name.

   Check: `checks.md` § *The docstrings name the one reader*:
   - `grep -q sdlc_path scripts/run_records.py`;
   - `grep -q run_records plugins/factory/scripts/factory.py`;
   - `git grep -n -E "run_records[^\n]*(keeps a copy|keeps copies|copies)" -- plugins/factory/scripts` prints nothing.
10. R10. The docs map say the same:
    - AGENTS.md's *Modules loaded by path* and *The factory* paragraphs, `docs/REFERENCE.md`'s line on autopilot's band, and `plugins/factory/README.md` say that a run's records are read in `scripts/run_records.py` alone, which both scripts load, the factory through `sdlc_path()`.
    - AGENTS.md says that every factory command, not only `fresh`, `upgrade` and the landing, needs the `sdlc` of its own version beside it.

    Check: `checks.md` § *The map names the one reader*:
    - `grep -l "run_records.py" AGENTS.md docs/REFERENCE.md plugins/factory/README.md` lists all three files;
    - `grep -c "sdlc_path" AGENTS.md` is at least what it is on the base plus one.

## Design

**The module.** `git mv scripts/factory_records.py scripts/run_records.py`.

- Its contents stay as they are: the readers the factory also defines, plus core's own readers over the records (`reading()`, `card_reading()`, `run_counts()`, `autonomy_counts()`, `spec_counts()`, `rework_causes()`, `seed_drafts()` and the rest). These are pure, so the factory loading them costs only a compile, which `__pycache__` caches.
- The module becomes the original of every name it shares with the factory: those names are deleted from the factory's files. A record the factory adds or changes from now on is read here alone.

**`sdlc.py`.**

- `_load_factory_records()` becomes `_load_run_records()`, which binds `run_records`.
- Each `factory_records.<name>` becomes `run_records.<name>`.
- `board.py`, `closing.py` and `retro.py` read `sdlc.run_records.<name>`.
- Nothing else in core moves:
  - `needs_of()`, `column()`, `seen_stage()`, `answered()`, `decide_step()` and `FACTORY_STOP_NEEDS` stay in `sdlc.py`;
  - `CONSUMER_NAMES` still pins them there;
  - `UNRELATED` (`sdlc.py`'s own `MOVES_RE` and `ENTRY_RE`) is unchanged.
- Core's writes for the factory (`_vouch()`'s ledger line, the hand gate's ticket and hold) already go through the module's `ledger_line()` and ticket names. After the move, those are the factory's own definitions, so the writer's copy goes too.

**`factory.py`.**

- A `_load_run_records()` sits beside `_load_evidence()` at the top, before any name that reads the module while `factory.py` loads (for example, tuples built from `PURPOSES` or `REVIEWERS`).
- `FACTORY_ROOT`, `_plugin()` and `sdlc_path()` move above it. They read only the two manifests.
- The loader takes `sdlc_path()`'s path and loads `path.parent / "run_records.py"` by `spec_from_file_location`, binding nothing into it. The module name has no `sdlc` in it, so `test_the_factory_never_loads_sdlc_py` still holds.
- On a refusal, it prints `factory.py can't read a run's records: <why>` on stderr and exits 1. No command runs.
- `factory.py` reads the moved names as `run_records.<name>`. The bound modules read them as `factory.run_records.<name>`.
- No alias line (`LEDGER_RE = run_records.LEDGER_RE`) and no re-export: R5 counts those as a second definition.
- `ruff`'s undefined-name check catches a bare name `factory.py` no longer defines. R6 catches one read through a binding.

**Which names move.**

- Every top-level name both sides define today. The constants, regexes and paths are equal by today's pin, so they move as they are.
- A function moves when its two definitions take the same parameters and have the same body once docstrings are dropped. Those I read are the same (`read_step()`, `read_land_step()`, `read_owed()`, `read_unrun()`, `queue_order()`, `take_plan()`, `read_hold()`, `read_instructions()`, `seen_note()`, `seed_entries()` and others).
- A same-named pair that differs stays, listed in `KEPT_APART` with why. That covers different parameters, or a factory wrapper that reads a file and then applies the module's text rule: such a wrapper keeps its name and calls `run_records.<name>` for the rule.
- A pair whose bodies differ is a reading this change keeps, not one it merges. Merging one would change a reader's fields, which R8 forbids.

**Copies under different names.** A module function pinned by behaviour to a `factory.py` function of another name keeps its pin, for example `test_core_reads_unbuilt_answers_as_the_factory_does`. Those pairs aren't defined twice under one name, and merging them is the same kind of change as merging `reading()` with `card_reading()`. A pin left comparing a moved name on both sides breaks by itself, since `factory.<name>` no longer exists. The builder removes it, or points it at the one definition.

**Tests.**

- In `tests/test_modules.py`:
  - `RECORDS_PY` points at `run_records.py`;
  - the seven tests of R2 to R7 are added, rewritten or removed;
  - `test_the_record_readers_live_in_factory_records`, `test_no_factory_record_is_named_outside_its_reader` and `test_no_seed_folder_is_named_outside_its_reader` keep their rules under the new name.
- In every other test file, the changes are mechanical: `factory_records` → `run_records`, and a stand-in for a moved name set on `factory.run_records` instead of `factory`. No expected value changes.
- `tests/round_gate.py` names `scripts/run_records.py`, with its reason reworded: "the one reader of a run's records, loaded by both scripts".

**Edge cases.**

- On a refusal, `instruct --hook`, the factory's `SessionStart` hook, exits 1 too. A hook's failure is shown in the session and not acted on.
- `command-run`, the wrapper on an agent's Bash calls, loads the module on each call. No agent session starts after a refusal, because the command that would start it has already refused.
- A long-lived process keeps the module it loaded:
  - autopilot's loop already ends when `sdlc`'s `scripts/` changes under it (`code_changed()`, `SDLC_OWN`);
  - `train --run`'s steps are subprocesses that load the module afresh, as they load `factory.py` today.

**Boundaries.**

- Always:
  - move code, never change a record's text or a reader's fields;
  - rename by `git mv`;
  - keep each kept pair visible in `KEPT_APART`.
- Asks first: merging any kept pair, or a differently named copy (`unbuilt()` and its factory twin, `reading()` beside `card_reading()`); changing any writer.
- Never:
  - edit the register, `.sdlc/retros/`, `.sdlc/DIRECTION.md` or a recorded fixture;
  - touch the other pinned copies (`risk_paths()`, `[machine] slots`, `key_line()`, the command registry, `FRESH_RE`, `CASES_RE`, `_utf8_streams`);
  - add a fallback that loads a module of another version.

## Contracts touched

- **`factory.py` never imports `sdlc.py`.** It still doesn't. It loads `run_records.py`, a pure module that names no `sdlc`, loads nothing and has nothing bound into it. `test_the_factory_never_loads_sdlc_py` keeps passing; only its docstring's "copies what it parses" goes. Core still never runs `factory.py`.
- **Modules loaded by path, never imported; `metrics.py`, `indicators.py` and the records module pure.** Kept: `run_records.py` is loaded by path in both scripts, and R2 pins it pure. AGENTS.md's list renames it, and its claim that "core's copies of a run's records live in `scripts/factory_records.py` alone, under `factory.py`'s names" becomes: a run's records are read in `scripts/run_records.py` alone, which both scripts load, and no other core file names a record.
- **`sdlc`'s cached copy carries `plugins/factory/` and never loads it** (`test_sdlc_loads_nothing_from_plugins`). Untouched. The new load goes the other way, from the factory into `sdlc`'s `scripts/`, the direction `sdlc_path()` already takes.
- **The factory runs `sdlc` of its own version (`sdlc_path()`). This contract changes, and the change needs your decision.**
  - Today only `fresh`, `upgrade` and the landing need it. After this change, every `factory.py` command needs the `sdlc` of its own version beside it, and refuses without it (R4).
  - The intent's constraint that "the factory's commands that don't land a change must still run wherever they run today" holds wherever the two plugins are installed at one version. That is the only way they are released (`[release] version_files`).
  - It stops holding where the cache lacks the factory's own `sdlc` version. The design chooses refusing, naming why, over reading a run's records with another version's rules.
  - AGENTS.md and `factory.py`'s docstring say so (R9, R10).
- **The scripts run on Windows.** The module already imports only the standard library, with no platform module at the top. The loader builds its path with `Path`, and R4's test is `portable`.
- **Two versions of the plugin's code in one run** (REVIEW.md). `factory.py` always reads with the module of its own version, which is also the version whose `ship` and `close` its landing runs. Autopilot's loop already ends a run whose `sdlc` `scripts/` changed.
- **A doc's claim the change made false** (REVIEW.md). Covered by R1's grep, R9 and R10. The comments in `factory.py`, `landing.py`, `holding.py`, `parking.py` and `run_state.py` that say "`factory_records.py` keeps a copy, pinned" go.

## Alternatives rejected

- **Keep the copies and their pins.** That is the problem: each record change paid twice, and two copies can share one wrong rule (2026-12-20-6).
- **Remove the module, or merge the two scripts.** The intent rejects both. Core must read a run's records without the factory installed, and merging breaks the boundary that keeps the factory optional.
- **Put the module in `plugins/factory/scripts/` and have core load it from its own cached copy.** It would never refuse, since each side would read its own version. But core would then depend on the optional plugin's folder, against "`sdlc`'s cached copy never loads it". The scratch plugin copies in `tests/test_adoption.py` and `tests/test_train.py`, which take `.claude-plugin`, `scripts`, `templates`, `defaults` and `guide` alone, would also lose it.
- **A copy written into the factory's folder at release.** Still two files, which a checkout between releases lets drift, and a release step that writes code.
- **Keep the name `factory_records.py` for the one module.** It would save about 600 reference edits across 51 files. But the intent asks that `factory_records.py` keep only what is core's own, or be gone. This is your call, in the questions.
- **Split into two modules.** `run_records.py` would hold what both read, and `factory_records.py` would keep core's own readers, reaching the shared names through a `records` binding. The factory would load only what it reads. But core's readers would read every shared name through a third binding, the board, close and retro would still change their paths for each shared name, and every name and helper would need sorting. One module gives the same gain in files per change with less mechanism.
- **Alias lines in `factory.py` to keep its call sites as they are.** That is a list of names to keep in step: the copy problem again, smaller. R5 refuses them.
- **Move a first set now and the rest later.** Each phase would keep `test_every_shared_name_is_the_factorys` running next to the new rule, paying for both until the last phase. The move is mechanical: equal constants and identical bodies, with `ruff` and R6 catching a missed name.
- **Move the writers too (`step_text()` and the rest).** That would put a record's format in one place. But the intent asks for the readers, so it is left for a later change.
- **Load lazily, so commands that read no record still run on a refusal.** Nearly every command reads a moved name, several of them while `factory.py` loads. The few left, such as `config` and `sdlc-path`, don't justify a second path.
- **Take in the board drawer nit (2026-12-20-32).** Its fix is a sentence in `scripts/board.html`, which this design doesn't edit. It would add a UI change to a move of code.

## Verification

- `./check.sh` passes:
  - `ruff check` and `ruff format --check` are clean;
  - pytest reports all passed, its count at least the base's minus the six tests R7 removes, plus the new tests;
  - `claude plugin validate --strict` passes.
- `uv run --group dev pytest -q tests/test_modules.py` passes, with `test_run_records_is_pure_and_loaded_twice`, `test_the_factory_refuses_without_its_own_sdlc`, `test_no_record_reader_is_defined_twice` and `test_every_bound_record_name_exists` among the tests run.
- `uv run --group dev pytest -q -m portable` passes, the refusal test included.
- From the clone, `uv run --quiet --script plugins/factory/scripts/factory.py config` prints its JSON and exits 0. `uv run --quiet --script scripts/sdlc.py status` prints what it printed before.
- `git log --follow --oneline -- scripts/run_records.py` lists the old module's commits.
- The `checks.md` sections of R1, R7, R9 and R10 exit 0 through `accept`.
- Yours to check, as the person:
  - After the release, with `sdlc` and `sdlc-factory` installed from the marketplace at one version, `/sdlc:status` and the board show a factory run as they did before.
  - A factory skill run where the cache has no `sdlc` of the factory's version stops with the one line naming it.
  - At the next retrospective: the files touched per factory record change, and whether `scripts/run_records.py` has simply taken `factory_records.py`'s place in `hotspots`.

