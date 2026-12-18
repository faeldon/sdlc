I've built all five slices of change 435, and the work is uncommitted in its worktree. The full suite ran once and had one failure: a test that fixes the land skill's list of allowed commands, which this change adds `sweep` to on purpose. I updated that test and reran its file (547 passed). I haven't rerun the full suite since.

**Slices built**
1. **Busy lock (R1, R15).** `agent` (when it names a change), `gate`, `check` and `precheck` now each hold a lock file in the git common dir for their whole run. The lock is taken before any wait for machine slots, and each process removes its own file on exit. A file left by a killed process reads as not running; the next run on the same change removes it once it is over 60 seconds old. The lock is taken in `run_command()`, which `main()` now calls. So every real `factory.py` process takes it, but tests that call a `cmd_*` function directly don't.
2. **Owed record (R2–R4).** Each command R2 lists writes `runs/owed.md` as it ends on a change at `stage: build`, including when refused. It records the step from a fresh `loop_state` reading, whose step it is, which command wrote it, and when. It is written before the lock is released. `owed_by()` decides whose step each one is. Nothing in the loop reads the record.
3. **`factory.py sweep` (R5–R8).** A new read-only command. For each change at `stage: build` it gives the step owed, whose it is, whether anything is running on it, since when it has been idle, and whether it is stalled.
4. **`/sdlc:status` and the board (R9–R12).** Core reads the record and tries the locks through new copies in `factory_records.py`, which a test checks against the factory's. `stalled_of()` decides; it reads no clock or file itself. `column()` returns `stalled` right after Needs you. `status` prints a `■ Stalled` section with a line `stalled at <step> since HH:MM UTC: /sdlc-factory:build NNN`. `status --json` gains a `changes` list, each with a `stalled` field. The board has a Stalled column and the same line on its cards.
5. **Skills and docs (R13, R14).** Both skills tell the supervisor to run `sweep` after a context summary, and each has a rule for it. REFERENCE.md, the factory README, FEATURES.md and AGENTS.md describe it. `checks.md` holds the two acceptance checks; both pass.

**Tests added**
- `tests/test_factory_sweep.py`:
  - R1: a real `agent` process with a stand-in `claude` that blocks holds the lock while it runs, and leaves no lock or file after.
  - R15: the lock round trip, marked portable, plus a test that a dead lock file is removed only by the next run on the same change.
  - R2: a test for each of the 11 writers, checked against what `verdicts` prints right after, plus no record from a plain `verdicts` or at another stage.
  - R3: `owed_by()` over every step in `STEPS`, and every way a stop can take.
  - R4: no function the loop can reach names the owed record.
  - R5: a change idle at `gate` past 10 minutes is stalled; inside the minutes, or with no record, it isn't.
  - R6: a lock held by a child process means not stalled even with a days-old record; with no git common dir, `stalled` is null.
  - R7: a READY change shows at `handback`, in `sweep` and in `status --json`.
  - R8: `sweep` changes no file in the worktree or the git common dir.
- `tests/test_stalled.py` (R9–R12): one test per condition of `stalled_of()`, using a fixed date years back so a version that read the real clock would fail. Also autopilot's lock, the column order, the status text and JSON, the board's card and page, and `status --json` writing nothing while a lock is held.
- `tests/test_modules.py`: core's copies stay pinned to the factory's, and the two `read_owed()` functions agree on every sample.

**Named tests run**
- 951 passed, 68 skipped: the two new files plus the modules, board, feature-map, Windows and git-reads tests.
- 547 passed: `tests/test_skills.py`, after the fix.
- Before writing the code, the new tests failed because the new names and the `sweep` command didn't exist yet.

**`plan.md`** now also lists the status skill and the three existing tests whose fixed lists gained the new item. `notes.md` has nothing left in it.

**Where I went past or differed from the spec**
- I edited `skills/status/SKILL.md`, which the spec doesn't list: it called Needs you "the board's sixth state", which this change made false. It now describes `■ Stalled`.
- The R4 test stops its call graph at `main()`, the script's entry point. Without that, functions in different modules that share a name make false links to `main()`.
- R14 assumed `tests/test_feature_map.py` fails on a command FEATURES.md doesn't map. It only checks fixed terms such as board columns, so it required the `Stalled` entry; I added the `sweep` entry anyway.

- DECISION: [default] Print `■ Stalled` in `/sdlc:status` only when it holds a change, just above Needs you. Going ahead with that unless told otherwise.
  - OPTION: only when non-empty — status reads as it does today most of the time, as the Gate queue section does; the section can't be counted on to appear
  - OPTION: always, like Planned to Landing — always in the same place; every status output grows a line
  - WHY: a stall is rare, and the sections that only sometimes have content are already left out when empty
- DECISION: [default] The land skill reports a stalled build and names `/sdlc-factory:build NNN` rather than reading `verdicts` itself. Going ahead with that unless told otherwise.
  - OPTION: name the build command — the land skill keeps its short rule list; the person or the build session takes the step
  - OPTION: add `decisions` and `verdicts` rules to land — it could take the step itself, but land would grow into running builds
  - WHY: R13's other half is the build skill's, and `test_land_runs_the_train_unattended` keeps land to the commands it runs itself
- DECISION: [default] The lock and the record are written in `main()`'s dispatch (`run_command()`), not inside each `cmd_*` function. Going ahead with that unless told otherwise.
  - OPTION: in the dispatch — every real process does it, including the train's and autopilot's children; tests that call a `cmd_*` directly don't, so existing tests stay unchanged
  - OPTION: inside each `cmd_*` — in-process callers do it too; many existing tests would find a new file in `runs/`
  - WHY: the stall comes from real processes whose exit was missed, and a process always goes through `main()`

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_factory_sweep.py tests/test_stalled.py tests/test_modules.py tests/test_board.py tests/test_feature_map.py tests/test_windows.py tests/test_git_reads.py
$ uv run --group dev pytest -q tests/test_skills.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 435
```
