---
id: 434
slug: a-ledger-for-the-persons-queue-instructions
kind: spec
created: 2026-12-18
updated: 2026-12-18
---

# 434 — A durable home for the person's instructions about the factory's queue · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-17-21, 2026-12-18-2

Assumptions checked in the code: the factory keeps its cross-change state in the git common dir (`_slot_dir()`, `TRAIN_STATE`, `RECORDS_LEDGER`, the gate queue's tickets), never in a tree. `tell` is the template for the person's write: words come from a file, it is refused under `AGENT_SESSION_ENV`, and it commits nothing (`cmd_tell()`). Core reads a factory record only through `scripts/factory_records.py`, whose copies `tests/test_modules.py` pins. `factory_records.py` is pure, so whoever calls it does the git reads. `status` and the board write nothing. `released_by()` in `landing.py` builds the landing's `released`, and `_start_out()` builds `start`'s. These requirements assume the ledger lives in the git common dir. Whether to keep that is left to the person in the open questions.

1. R1. `factory.py instruct --names <ids> --until <condition>` reads the person's words from `.sdlc/reports/instruction.md` in the main checkout (`main_checkout()`). It appends one `line` row to `sdlc-factory-supervisor.jsonl` in the git common dir (`SUPERVISOR_LEDGER`), then removes the words file. The row holds: `id` (`S<n>`, one past the highest in the file), `at` (a UTC stamp, `_stamp_of(_clock())`), `by: person`, `words` (byte for byte, stripped), `names` (the ids given) and `until`. The command's output gives the `id` and the `words` it wrote. A test in `tests/test_supervisor.py` writes a line from a words file and asserts the row's fields and that the words file is gone. It fails if the words came from anywhere but the file.
2. R2. `instruct` refuses and writes nothing (a test for each case asserts that the ledger and the words file are unchanged): there's no words file, or it's empty, or it runs over more than one line; `--names` holds an id that is neither a change number (`DEP_ID_RE`) nor a seed id (`YYYY-MM-DD-N`); `--until` is not `lands:<NNN>` or `said`; or a `lands:` id isn't an open change by `holding.dep_states()` (`waits`). No flag takes the person's words: the test asserts that the parser has no option that does.
3. R3. `instruct` refuses inside an agent's session (`AGENT_SESSION_ENV` set), writing nothing, with the same wording rule as `tell`. A test sets the variable and asserts the refusal and an unchanged ledger. A second test runs `instruct` through `child_env()` with a session's marker and asserts the same. This is the intent's "no agent session can write the ledger".
4. R4. `--points <kind>:<ref>` (repeatable) records that the instruction's effect is carried by an existing mechanism, rather than repeating it. The kinds are `hold:<NNN>` (that change's `runs/held.md` exists and has a `HELD:` line, `holding.held()`), `depends_on:<NNN>` (that change's intent has a non-empty `depends_on:`), `direction:<NNN>/R<n>` (that `R<n>` line is in that change's `decisions.md`) and `after:<seed id>` (the shape alone). A pointer the script can't find is refused, and nothing is written. Tests cover one accepted and one refused pointer of each checked kind.
5. R5. `instruct --close S<n>` appends a `close` row (`id`, `at`, `by: person`, `why: said`), refused inside an agent's session as R3 is. It is also refused for an id with no line or one already closed. A test closes a line and asserts the earlier `line` row is unchanged: the ledger only ever grows.
6. R6. A line with `until: lands:<NNN>` reads closed, with `why: landed`, once `<NNN>` has a `Close` commit on the base branch's first-parent line. This comes from the reading, never from a write: `factory_records.instruction_state(rows, closed_names)` is pure, and its callers pass the closed names (`closes()` in the factory, `closed_changes()` in core). A line whose `lands:` change is neither open nor closed (dropped, or gone) reads open with `stale: true`. A test makes the named change's `Close` commit in a scratch repo and asserts the line reads closed, while the ledger file's bytes are unchanged.
7. R7. `instruct --list` prints every open line as JSON (`id`, `at`, `words`, `names`, `until`, `points`, `stale`) and writes nothing. This is what the skills read. A test asserts that closed lines are left out and that the file's bytes and mtime are unchanged after a call.
8. R8. `/sdlc:status` prints a section of its own, *Your instructions*, after the register and before the gate queue. It has one line per open instruction: its id, its words, what it names, its condition and any pointer. `status --json` gains `instructions`, the same list. With no ledger, or none open, there is no section and `instructions: []`. A test in `tests/test_status.py` asserts that an open line is printed and in the JSON, that a closed one (closed by `--close` or by landing) is absent, and that `status` writes nothing to the git common dir.
9. R9. The board's `state()` gains `instructions` (as in R8), and the page shows them in a band of their own, each built with `textContent`. A test in `tests/test_board.py` asserts the field lists open lines and leaves closed ones out. The existing test that no node is built from an HTML string covers the band.
10. R10. `start`'s output (every `--for`) gains `instructions`: the open lines whose `names` match the change by `names_change()`, or whose `names` hold the seed's id on the seed path. A test asserts that a line naming the change appears in `start NNN`'s output and that a line naming another change doesn't.
11. R11. Each item of the landing's `released` (`released_by()`, as `land --close` and `train --run`'s end report give it) gains `instructions`: the open lines naming that released change. A test closes a change that releases a held one, with an open line naming the held one, and asserts the item names the line's id and words. A second test asserts that `land --close` still reports `released` when the ledger is missing or unreadable (`instructions: []`, plus a `released_problem` note, as an unreadable hold already gets).
12. R12. The ledger never acts. `instruct` writes no change folder, no `depends_on:`, no `runs/held.md`, no commit, and runs no host command or agent. `start`, `hold --release` and `released_by()`'s `starts` read the same whatever the ledger holds. A test runs `start --for build` on a held change with and without an open line naming it and asserts `released` is equal apart from `instructions`.
13. R13. `factory_records.py` gains `SUPERVISOR_LEDGER`, `read_instructions()` and `instruction_state()`, the factory's copies of the same names. Their entry in `tests/test_modules.py`'s list of copied names is pinned against `factory.py`'s, so a drift fails `tests/test_modules.py`.
14. R14. The build and land skills each name, in their `SKILL.md`: run `factory.py instruct --list` after a context summary and before a step on a change or seed, then act on what it shows (a hold through `hold`, never the ledger itself). The build skill's new *Words about the queue* section `Write`s the person's words, as they gave them, to `.sdlc/reports/instruction.md`, then runs `instruct`. It never puts words on a command line. Each new command has its `Bash(...)` rule, which `tests/test_skills.py`'s rule tests check, and no new heading contains `WAIT`, which `tests/test_skills.py`'s one-WAIT test checks.
15. R15. `docs/REFERENCE.md` (the factory's records in the git common dir, and *Status*), `plugins/factory/README.md` (the command table), `docs/FEATURES.md` and `docs/PROCESS.md` name `instruct` and the ledger. `tests/test_feature_map.py` fails while the new command is missing from the maps. The AGENTS.md factory paragraph names the ledger beside `tell` as the person's write and among the git-common-dir files core reads: checked by the `checks.md` section *Supervisor ledger named in AGENTS.md*.
16. R16. Nit 2026-12-17-21: `_train_stop()`'s `committed` is `_landing_commit(tree, name) is not None` alone, without `mine.get("pre") or`. The existing train-stop tests in `tests/test_train.py` still pass. The `checks.md` section *Train stop reads the landing commit alone* greps `landing.py` for `mine.get("pre") or _landing_commit` and expects no match.
17. R17. Nit 2026-12-18-2: `docs/REFERENCE.md`'s *How a release is noticed* reads "No hook runs before a shell call: see *Output checks*, below." in place of "*Output checks*, below, say why". The `checks.md` section *Output checks pointer reworded* greps for the old phrase and expects no match.
18. R18. Windows: the ledger is written with `_record_write(…, append=True)` (`newline="\n"`, no symlink followed), under `SUPERVISOR_LOCK` in the git common dir, so two supervisors can never hand out one `S<n>` twice. No platform module is imported at the top. A test is marked `portable`, writes two lines concurrently from threads and asserts the ids are distinct. `tests/test_windows.py`'s scans pass.
19. R19. `./check.sh` passes.

## Design

**The ledger.** `sdlc-factory-supervisor.jsonl` sits in the git common dir, beside the train state and the records ledger, so it never rides on a change's branch and no drop or landing conflicts on it. It is append-only JSON lines of two kinds:

- `{"kind": "line", "id": "S3", "at": "<UTC>", "by": "person", "words": "…", "names": ["431", "2026-12-18-3"], "until": "lands:430" | "said", "points": ["hold:431"]}`
- `{"kind": "close", "id": "S3", "at": "<UTC>", "by": "person", "why": "said"}`

A line's state is read, never stored. `instruction_state(rows, closed_names)` folds the rows: a `close` row closes its id, and a `lands:<NNN>` whose `NNN` is in `closed_names` (by `names_change()`) closes with `why: landed`. A malformed row is skipped and counted in a `problems` list, which status shows as a single note. This is how a hold's `RELEASED:` keeps the record: the history is the file itself, and nothing is ever rewritten.

**The command: `factory.py instruct`.** It lives in `factory.py` beside `tell`, as one `@command` with three forms:

- write (`--names`, `--until`, optional repeated `--points`);
- `--close S<n>`;
- `--list`.

Both writing forms:

- check `AGENT_SESSION_ENV` first, as `cmd_tell()` does;
- take `SUPERVISOR_LOCK` with `_try_lock()` in a short bounded retry, as the records ledger's writer does;
- compute the next id, append the row with `_record_write(append=True)`, and remove the words file last. A crash between the two leaves the words to be resent, and a rerun with the same words writes a second line, which the person can close: the same trade `tell` makes.

`--list` takes no lock. It reads the file, gets `closes()` for the base branch (`_base()`), and prints the open lines. `--names` and `--points` are ids and refs, not the person's words, so they go on the command line as `hold --on` does. Only `words` comes from a file.

**Why the words file is in `.sdlc/reports/`.** An instruction may name no change yet, so it has no change folder for a `runs/` file. `.sdlc/reports/` in the main checkout already ignores itself (its `.gitignore` is `*`), so the file never dirties a checkout. The skill writes it with `Write`, as it writes `runs/tell.md`.

**Mapping onto existing mechanisms.** Some instructions map onto a mechanism that already exists:

- "hold B until we've read A" is a `hold` (the person's answer through the build skill's hold path), and then an `instruct … --points hold:B`.
- "seed X waits for Y" is an `After:` line through the register skills, plus `--points after:X`.
- A direction is `tell`, plus `--points direction:NNN/R<n>`.

The skill section says to record the mechanism first and point at it. The ledger repeats no effect. For "land A alone first", or "don't auto-continue B when A lands", no mechanism exists, so the line is the only record and the supervisor acts on it when it reads it.

**Readers.** Each reader gets the same open list:

- `start` (`_start_out()`) adds `instructions` for the change or seed it reads.
- `released_by()` adds `instructions` to each item.
- Core's `status` (`sdlc.py`, beside `gate_queue()`) reads the file from `git_common_dir(home)`, calls `factory_records.read_instructions()` and `instruction_state()` with the names from `closed_changes()`, and marks a `lands:` id that is in neither the open list nor the closed names as `stale`.
- `board.state()` calls the same `sdlc` helper (`instructions(home, trunk)`), so the two never disagree.

All of them read only: no lock is created, and nothing is written. `print_status()` prints *Your instructions* as a section of its own, not under *Needs you*: an open line is a standing note, not a step waiting on the person.

**Skills.** In `plugins/factory/skills/build/SKILL.md`:

- a sentence in the run's opening steps: after a context summary, and before a step on a change or seed, run `instruct --list`;
- a new section, *Words about the queue*, beside *Words for a running change*: record the mechanism first where one fits, then `Write` the words and run `instruct`, saying back the id and the words reported;
- how to close a line with `--close` when the person says so.

`plugins/factory/skills/land/SKILL.md` gets the reading sentence and one more: when `released` names an instruction, show its words with the released change before saying it may start. Neither skill gains a WAIT.

**Edge cases.**

- A `lands:` change dropped later: the line reads open and `stale`, and status says to close it.
- A seed opened as a change: the line still names the seed id. `start` on the seed path matches it, and once the change exists the person's `--names` should carry the number. Matching a seed id to its change is left out (see the questions).
- A missing or unreadable ledger reads as no lines. In `released_by()` it is reported, never fatal: the change has landed.

**The nits.** `_train_stop()` loses the `pre` half, as the nit argues: a change with `pre` is put back to it, and that is its landing commit. In REFERENCE.md, one sentence is reworded.

## Contracts touched

- **The person's words never go on a command line, and no agent writes them** (`tell`'s rule, `AGENT_SESSION_ENV`). `instruct` reads words only from a file and refuses in an agent's session (R1–R3, R5). The ids and pointers on its command line are references, as `hold --on` takes.
- **Writes before a WAIT are named exceptions.** `instruct` is not one: like `tell`, it is the person's own write of their own words, made at their request, deciding nothing (R12). The AGENTS.md factory paragraph says so beside `tell` (R15). No eighth/ninth exception is added.
- **Core reads a factory record only through `factory_records.py`'s pinned copies.** The ledger's name and parsing are copied there and pinned (R13). `sdlc.py` and `board.py` name no record themselves.
- **`status` and the board write nothing, and the board builds nodes with `textContent`** (R8, R9).
- **`factory_records.py` is pure.** `instruction_state()` takes the closed names from its caller and runs no git (R6).
- **Cross-change state lives in the git common dir, never in a tree; the register is committed only by `inbox-commit`.** The ledger is in the common dir, so it never rides a branch and no commit is made (Constraint 2). The register is untouched: an `After:` pointer names a seed, and nothing writes the register.
- **Autopilot** neither reads nor writes the ledger in this change. Its children run without `AGENT_SESSION_ENV`, but no autopilot step calls `instruct`. `test_only_autopilot_names_by_autopilot` is untouched, since there is no `--by` form.
- **The factory never imports `sdlc.py`.** `instruct` uses its own `closes()`, and core uses `closed_changes()`.
- **Windows** (R18): `newline="\n"`, locks imported inside functions, `as_posix()` on shown paths.
- **Nothing names a host.** A line holds only what the person typed in their own repo, and the ledger never leaves the git common dir. Tests use neutral words.

No invariant needs to change.

## Alternatives rejected

- **A committed file on the base branch (`.sdlc/work/supervisor.md`), committed alone like the register.** It would put the instructions in history and in every clone, but every write would need a commit on the base branch from the main checkout. That is a new committing path beside `inbox-commit` and the landing, under `_main_lock()`, which the factory doesn't hold, so close would race it. The person's call (see the questions).
- **Widening `hold` to seeds, landing order and arbitrary conditions.** `hold` is a run's approval, spent once (`spend_hold()`). "Land A alone first" approves nothing, and a hold refused under autopilot would make the ledger refused there too.
- **The subtraction: one record of what the person said, in place of `runs/held.md` and directions.** Those are read by machinery that decides (release, the builder), and folding them into prose the script can't act on would lose that. The ledger points at them instead.
- **Having the landing refuse to release a change an open line names.** The intent's constraint says the ledger never acts. A line that should stop a run does it through `hold` or `depends_on:`, which already stop one. So the landing names the line and refuses nothing.
- **Putting open lines under *Needs you*.** *Needs you* means a step waits on the person. An open instruction is a note the supervisor keeps, often for days, and under *Needs you* it would always show.
- **Taking the words as a flag.** This would break `tell`'s rule and put the person's words in shell history and in every permission prompt.
- **Writing the close as a rewrite of the line.** An append-only file keeps what was said and when it ended, and two writers can never lose each other's rows.

## Verification

- `./check.sh`: ruff and the format check are clean, pytest passes all of it (including `tests/test_supervisor.py`, `tests/test_status.py`, `tests/test_board.py`, `tests/test_modules.py`, `tests/test_skills.py`, `tests/test_feature_map.py`, `tests/test_windows.py`), and `claude plugin validate --strict` passes.
- `uv run --group dev pytest -q -m portable` passes, the concurrent-write test included.
- The `checks.md` sections *Supervisor ledger named in AGENTS.md*, *Train stop reads the landing commit alone* and *Output checks pointer reworded* each pass through `accept`.
- The person's, in a real session (not a requirement's check): run `/sdlc-factory:build`, say "hold 431 until we've read 430's design" and see it recorded as a hold plus `S1` pointing at it. Run `/sdlc:status` and see *Your instructions* list `S1`. Open the board and see the band. Land 430 and see `released` name `S1` for 431. Then let the session compact and ask the supervisor what it was told about 431.

Boundaries: it always takes words from the file and refuses in an agent's session. It asks first about nothing (it is the person's own write, at their request). It never holds, starts, lands, commits, edits a change folder or the register, or runs under autopilot's name.

