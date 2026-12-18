I've built all of 434 (R1–R19), uncommitted. The full gate passes (6608 passed, 76 skipped, `claude plugin validate --strict` passes), and the three `checks.md` sections pass.

## What was built, slice by slice

1. **Reading the ledger.** `factory.py` gains `read_instructions(text)` and `instruction_state(rows, closed_names, open_names=None)`. A line's state is worked out each time it is read, never stored: closed by a `close` row (`why: said`), closed by its `lands:` change's `Close` commit (`why: landed`), or open and `stale` when its `lands:` change is neither open nor closed. Rows that won't read are skipped and listed in `problems`. `factory_records.py` has identical copies, pinned (R6, R13).
2. **`instruct --names <ids> --until <lands:NNN|said> [--points …]`.** It reads the words from `.sdlc/reports/instruction.md` in the main checkout and appends a line `S<n>` under `sdlc-factory-supervisor.lock`, then removes the words file. It refuses inside an agent's session, the same way `tell` does. It also refuses with no words file, an empty file or words over more than one line, an id that is neither a change number nor a seed id, a bad `--until`, a `lands:` change that isn't open, or a pointer it can't find (R1–R4, R18).
3. **`--close S<n>` and `--list`.** `--close` only appends a row; `--list` takes no lock and writes nothing (R5, R7).
4. **`start`.** Both `start` and the seed start add `instructions`; nothing `start` decides changes (R10, R12).
5. **The landing's `released`.** `released_by()` adds `instructions` to each item and takes an optional `problems` list; `land --close` turns any problem into `released_problem` (R11).
6. **Status and the board.** `sdlc.instructions()` (read-only) feeds a new *Your instructions* section in `status`, `instructions` in `status --json`, the board's `state()`, and a band on `board.html` built with `h()` (R8, R9).
7. **Skills, docs and nits.** The build skill gets a reading sentence and a *Words about the queue* section; the land skill reads the list in Step 0 and shows released lines in Step 4. Both get an `instruct` rule (R14). Docs updated in REFERENCE.md, the factory README, FEATURES.md, PROCESS.md and AGENTS.md (R15). The two nits are done: `_train_stop()` now reads the landing commit alone (R16), and REFERENCE.md's sentence is reworded (R17).

A bug I caught on the way: my first `UNTIL_RE` in `factory.py` replaced the park's `UNTIL_RE`, which `parking.py` reads as `factory.UNTIL_RE`. The full gate caught it through `test_a_repark_keeps_its_deadline`, and I renamed mine to `INSTRUCTION_UNTIL_RE`. I checked that no other new top-level name is defined twice.

## Tests added
- `tests/test_supervisor.py` (new, 31 tests): one per refusal case and pointer kind, plus writing a line, closing, landing, `--list`, `start` and the seed start, R12's "start is unchanged", `released_by`, and concurrent writes from two threads (`portable`). The first run failed as expected on the missing `INSTRUCTION_FILE`.
- `tests/test_status.py` (new): the section and the JSON list, closed lines absent, the stale line, and no `sdlc*` file in the git common dir changed by `status`.
- `tests/test_board.py`: `state()`'s `instructions`, and the band built through `h()`.
- `tests/test_modules.py`: the new names added to the pinned list, the ledger's filename added to the names only core's reader may spell, and a test that both copies give the same results on the same ledger text.
- `tests/test_land.py`: `land --close` with a missing and with an unreadable ledger. I wrote this one after the code it covers.
- `tests/test_feature_map.py`: `instruct` on both maps.

Two existing tests changed because the spec changes what they pin: `test_land_runs_the_train_unattended` (the land skill now has an `instruct` rule) and `test_a_close_reports_the_holds_it_released` (each `released` item now has `instructions`).

## plan.md
Written first, then updated for the rename, the words file's path being spelled out (`REPORTS` is defined later in the file), and the extra test files above. `notes.md` has nothing in it.

- DECISION: [default] Print *Your instructions* right after *Next up* (the register). Going ahead with that unless told otherwise.
  - OPTION: after Next up — this is the register R8 names; the section lands after the gate queue, because status prints the gate queue before Next up
  - OPTION: before the gate queue — keeps "before the gate queue", but puts it far from the register
  - WHY: R8 asks for "after the register and before the gate queue", but status prints them in the other order, so both can't hold
- DECISION: [default] A missing ledger gives `instructions: []` and no `released_problem`; only an unreadable one adds the note. Going ahead with that unless told otherwise.
  - OPTION: note only when unreadable — most repos have no ledger, so no noise on every landing
  - OPTION: note when missing too — follows R11's wording literally; every landing in a repo that never used `instruct` would carry a note
  - WHY: a missing ledger is the normal state; R11's "as an unreadable hold already gets" points at the unreadable case
- DECISION: [default] On the seed path, `start` matches lines naming the seed id it was given, not every id in the seed's group. Going ahead with that unless told otherwise.
  - OPTION: the given seed id only — what R10 says
  - OPTION: every id in the group — would catch a line naming a later seed of the group
  - WHY: R10 names "the seed's id"

- UNTESTABLE: none
- PERSON: run `/sdlc-factory:build`, say "hold 431 until we've read 430's design", and check it is recorded as a hold plus `S1` pointing at it; check `/sdlc:status`, the board's band, `released` after 430 lands, and that the supervisor recalls it after a context summary (the spec's Verification), the maintainer

## Evidence

```
$ cd <path-to-clone>/.claude/worktrees/434-a-ledger-for-the-persons-queue-instructions && uv run --group dev pytest -q tests/test_supervisor.py tests/test_status.py tests/test_modules.py tests/test_feature_map.py tests/test_skills.py tests/test_factory_park.py tests/test_git_reads.py tests/test_suite_shape.py
$ cd <path-to-clone>/.claude/worktrees/434-a-ledger-for-the-persons-queue-instructions && uv run --group dev pytest -q tests/test_board.py::test_the_state_lists_the_persons_open_instructions tests/test_land.py::test_a_close_reports_the_holds_it_released tests/test_land.py::test_land_close_reports_released_whatever_the_supervisor_ledger
$ cd <path-to-clone>/.claude/worktrees/434-a-ledger-for-the-persons-queue-instructions && uv run --group dev ruff check .
$ cd <path-to-clone>/.claude/worktrees/434-a-ledger-for-the-persons-queue-instructions && grep -q 'SUPERVISOR_LEDGER`, `cmd_instruct()`' AGENTS.md && grep -q 'the supervisor ledger in the git' AGENTS.md && ! grep -q 'mine.get("pre") or _landing_commit' plugins/factory/scripts/landing.py && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'below, say why' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'No hook runs before a shell call: see *Output checks*, below.'
$ cd <path-to-clone>/.claude/worktrees/434-a-ledger-for-the-persons-queue-instructions && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 434
```
