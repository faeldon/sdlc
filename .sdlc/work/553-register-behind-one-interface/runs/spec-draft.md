---
id: 553
slug: register-behind-one-interface
kind: spec
created: 2026-12-24
updated: 2026-12-24
---

# 553 — The register behind one interface, filed through the script · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-24-11

**The command**

R1. `sdlc.py inbox-commit --from <file>` reads one edit file (Design, *The edit file*), applies every operation in it to the main checkout's register and commits the register alone, as one commit on the base branch. Tests in `tests/test_register_edits.py` (new) cover file, update, retag, retire, and setting and removing each settable line. Each fails if the resulting register differs by one byte from its expected text.

R2. A commit made through `--from` is the one a hand edit gives today. A test makes the same edits in two copies of one repo, one through `--from` and one by writing the file and running `inbox-commit`, for `File`, `Update`, `Retire` (a bug's `Sdlc-Retired:` trailer and an idea's `Reason <id>:` line), `File …; Retire …` and `Triage #N` with an entry. It fails if the two trees or the two commit messages differ.

R3. One file may hold any mix of operations and gives one commit. A test sets `Theme:` on three entries, files a fourth, and fails unless there is exactly one new commit, `File <id>; Update <id>, <id>, <id>`.

R4. An operation that doesn't fit the register is refused, and nothing is written: filing an id already there; updating, setting or retiring an id that isn't; an update or a set that changes nothing; one id under two operations (several `Set` lines on different keys aside); a retirement with no reason. One parametrized test covers each, and fails if `HEAD`, the index or the register's bytes moved.

R5. Text that would not read back whole is refused, naming the entry and the line: an unfenced line starting with `#` in an entry's body, a key line given twice, a fence left open. A test for each fails if the entry is committed. A second test files a valid entry holding a fenced `## ` example and fails unless `inbox_entries()` returns it whole and every other entry unchanged.

R6. Every refusal `inbox-commit` gives today still holds with `--from`: wrong branch, stray uncommitted paths, `entry_problems()`, a reason outside the kind's `RETIRE_REASONS`, an entry an open change builds or takes in, `--notes` for an entry not filed, malformed verdicts. The existing cases in `tests/test_bugs.py` and `tests/test_output_checks.py` run in both forms and fail if either form lets one through.

R7. With `--from`, a register that already holds uncommitted edits is refused, so nobody else's half-made edit rides in the commit. A test fails if a second entry written by hand in the main checkout is committed or altered.

R8. `--from` gives the same result from a change's worktree as from the main checkout, and never touches the worktree's own copy of the register. A test runs it from a worktree whose copy is older, and fails if that copy changes or if an entry changed on the base branch since goes back to its old text.

R9. When git refuses the commit, the register and the index are left as they were, and the edit file stays for a rerun. After a commit, an edit file under `work.edits` is removed. A test with a failing `pre-commit` hook, and one with a passing commit, check both.

R10. With no register in the repo, `--from` starts it from the resolved `inbox.md` template, a host's override included. A test with an override fails if the committed file doesn't start with it.

R11. `sdlc.py entries [<id>…]` prints the main checkout's entries exactly as written, all or those named, from any checkout, and writes nothing. A test fails if the output differs from the register's own bytes for those entries, if an unknown id exits 0, or if a worktree's older copy is what it prints.

**One interface**

R12. `scripts/register_file.py` is the only code that reads or writes the current register's file in `scripts/`. A test in `tests/test_modules.py` lists each other top-level function that names `INBOX`, `register_path()` or a literal `inbox.md`, with its reason (history, a path to leave out of a count, `config`'s key), and fails on one not listed.

R13. A second backend is a second implementation and no edit to a caller. A test puts a stand-in behind `register_of()` that keeps its entries in another path, then runs `entries`, `inbox-commit --from`, `retro-commit --from` and a whole close. It fails if `.sdlc/work/inbox.md` is read or created, or if any of the four doesn't reach the stand-in.

R14. Close files and retires through the same `plan()` as the skills, inside its `Close` commit and under `_main_lock()`, both when it lands directly and through a pull request. `tests/test_register_lands.py` and `tests/test_pull_request.py` pass with no expected register text, commit subject or trailer changed, and a rerun still files each entry once.

R15. `sdlc.py retro-commit --from <file>` applies a retrospective's seeds and re-rank in the `Retrospective <date>` commit, holding `_main_lock()` from its reading to its commit. Tests in `tests/test_retro.py` fail if a file that updates or retires an entry is accepted, if an insight naming a seed in the same file is refused, or if a failed git step leaves the register changed.

R16. The form of `inbox-commit` that names ids from a worktree is gone. From a worktree without `--from`, it refuses and says to pass one. A test fails if it files anything.

**The skills**

R17. None of `/sdlc:idea`, `/sdlc:bug`, `/sdlc:triage` and `/sdlc:retro` tells the model to `Edit`, `Write` or `Read` the register, and `idea` and `bug` no longer list `Edit` in `allowed-tools`. A test in `tests/test_skills.py` reads each skill sentence by sentence, side files included, and fails on one that pairs any of the three with the register, `inbox.md` or `work.register`.

R18. Each of the four, and `/sdlc:intent`, reads the register with `sdlc.py entries`, with a `Bash(...)` rule written as it runs. The existing rule tests and the updated `READS_CONFIG` in `tests/test_skills.py` fail without it.

R19. The four WAITs ask the same questions, with the same answers and previews. The question and preview tests in `tests/test_skills.py` pass with their expected question text unchanged, and a new assertion fails if the edit file is written in any step before the WAIT.

R20. Each of the four `SKILL.md` files is smaller than on the base branch. The change's `checks.md`, *The four skills shrank*, compares each file's byte count with `git show <base>:<path>` and fails if one is equal or larger.

**Docs and config**

R21. `docs/REFERENCE.md` says how an entry is filed, edited and retired through `--from`, gives the edit file's shape once, documents `entries` and `work.edits`, and no longer describes filing by id from a worktree. `AGENTS.md`'s register paragraph names the interface, `docs/CONTRIBUTING.md`'s layout table has a row for the module, and `docs/PROCESS.md` lists the new calls. The change's `checks.md`, *The docs name the interface*, greps for each. `tests/test_feature_map.py` still passes, so *Architecture* stays within 400 lines and its blocks within 30.

R22. `.sdlc/config.toml` lists `scripts/register_file.py` under `[review] sensitive`, since it takes code out of a file listed there. The change's `checks.md`, *The register module gets the deep review*, checks it.

R23. (nit 2026-12-24-11) `docs/REFERENCE.md` says `/sdlc:close` deletes a fixed bug's entry in the `Close` commit, not that `sdlc.py ship` does. `skills/bug/SKILL.md` and `skills/intent/SKILL.md`, which this change edits and which make the same false claim, say so too. The change's `checks.md`, *Close deletes a fixed bug's entry*, greps for the old wording in all three.

## Design

### What the code says today

These were checked in the code and are taken as given:

- `cmd_inbox_commit()` compares the register's working copy with `HEAD` and works out the subject from the difference. It needs no list of operations, so `--from` only has to produce the new text. The rest of that function serves both forms.
- Three pieces of code already edit the register's text: `_splice_entries()`, `register_plan()` with `_without_entry()`, and the model's own `Edit`. They share an append rule but not a removal rule.
- The factory's landing never edits the register. It writes the change's `entries.md`, which close files. So the landing reaches the register through close, and moving close onto the interface moves the landing with it.
- `retro-commit` commits the register inside its own commit, without taking `_main_lock()`.

### The interface

`register_of(root)` in `sdlc.py` returns the register's backend. It is the one place a backend is chosen, and today it always returns `scripts/register_file.py`, loaded by path and bound to `sdlc.py`'s names as `closing.py` is. A later backend is a sibling file and one more branch here.

A backend has four calls:

| Call | What it does | The file backend |
|---|---|---|
| `read(root, at=None)` | the entries as written, now or at a commit | the checkout's `inbox.md`, or `git show` |
| `plan(home, edits, at=None, landing=False)` | what the edits make of the register, with what is filed, updated and retired, and the refusals; writes nothing | the new text, from the text `read()` gave |
| `write(home, plan)` | makes the plan the current register; returns how to undo it, or why it couldn't | writes the working copy, unless it changed since the plan read it |
| `files(plan)` | what the caller's commit must hold, by path | the register's path and its new text |

The plan's content is the backend's own. Callers read only its ids, the entries before and after in `parse_entries()`'s shape, and its refusals.

**What stays in core**, because it is true of any backend: the lock, `entry_problems()`, retirement reasons, open changes' claims, verdicts, design notes, and the commit with its subject and trailers. `parse_entries()` stays too, since `entries.md` and history are read with it.

**What moves into the backend:** `register_path()`'s use, `_entry_spans()` and one implementation each of append, replace, remove and set. `_splice_entries()` and `_without_entry()` go.

One edge changes on purpose. Close's removal rule stops at any `## ` line, even in a fenced example, which leaves the rest of that entry behind. The single removal rule respects fences, as `_entry_spans()` already does.

### The edit file

It has the shape a change's `entries.md` already has, with two more kinds of line before the first entry:

```
Retire 2026-10-02-1: duplicate
Set 2026-10-03-1 Priority: high
Set 2026-10-03-2 Theme:
Update 2026-10-04-1

## [2026-10-04-1] [idea] The entry as it becomes

Its whole text.

## [2026-10-05-1] [idea] A new entry

Its whole text.
```

- **An entry block** is filed. With an `Update <id>` line, it replaces the entry of that id where it stands. A retag is an update whose heading has the other tag.
- **`Set <id> <key>: <value>`** takes `Priority`, `Theme` or `Issue`. It replaces the line in place, or adds it after the entry's last key line, or after its prose when it has none. An empty value removes a `Priority:` or `Theme:` line; `Issue:` needs a value.
- **`Retire <id>: <reason>`** takes one of the kind's reasons, and replaces `--reason` in this form.

The verb is explicit so that two sessions given the same id by `next-entry` can't overwrite each other: the second is refused, where a plain "write this entry" would replace the first.

What the WAIT shows is what is written, because an entry block is copied as it stands. No render step is needed.

`held_entries()` keeps accepting only `Retire` lines and entries, so a change's `entries.md` means what it did and the factory's pinned copies don't move.

### Where the edit file goes

`config` gains `work.edits`, the main checkout's `.sdlc/reports/register/`, beside the filed notes the skills already write. After the yes, the skill writes `<first id>.md` there (`<date>.md` for a retrospective). One file per id keeps two sessions from sharing one.

`inbox-commit` and `retro-commit` make `.sdlc/reports/` ignore itself (`_reports_dir()`) before they read git's state, so the file never counts as a stray change, even in a repo with no reports folder yet.

### The commands

- **`inbox-commit --from <file>`** takes `--triaged`, `--why` and `--notes` as now, and refuses `--reason`. Under the lock it plans against the register, runs today's checks on the entries before and after, writes, commits, and undoes the write if git refuses.
- **`inbox-commit` without `--from`** still records an edit a person made by hand in the main checkout, and what close leaves uncommitted beside its own edits (`register_left`). Triage's verdict-only commit still needs no file.
- **`retro-commit --from <file>`** plans the same way, runs `register_drift()` on the result, checks the insights' seed ids against the register as it will be, and commits the register with the other files. New seeds also pass `entry_problems()` here, as they do in `inbox-commit`. A retrospective with no seed and no re-rank passes no file.
- **`entries`** prints entries, so a skill drafting an edit starts from the base branch's current text. It is granted by each skill's own rule and left out of `READ_ONLY`: a new entry there would tell every host to run setup again.

### Close

`register_plan()` stays in `closing.py`, and turns the intent and the held entries into edits: which seeds, bugs and nits leave, and what is filed. It calls `plan()` with `landing=True`, which reads a rerun as close does now. An entry already gone is `gone`, one already filed word for word is `skipped`, and one filed with other text is refused.

`_close_commit()` plans twice, against `HEAD` and against the working copy, as today. It stages `files()` of the first and calls `write()` with the second. The pull request path plans against the commit it is given and puts `files()` in the tree it builds.

### Skills

Step 5 in `idea` and `bug`, and the matching steps in `triage` and `retro`, become: write the approved text to the edit file, then run the command. The rules on where an entry goes, how one is deleted, where a `Theme:` line sits, and how to start a missing register are removed.

`/sdlc:idea --themes` no longer needs to stop in a worktree. Its reason was that a worktree's older copy would overwrite newer entries, and `Set` touches one line of the current entry.

### Boundaries

- **Always:** refuse before writing; commit the register alone, or inside close's or the retrospective's commit; keep the same subjects and trailers.
- **Ask first:** any change to a WAIT's question, or to what an existing register or `entries.md` means.
- **Never:** add a backend setting or any GitHub code (2026-12-24-18), move a register (2026-12-24-21), change how retro reads history (2026-12-24-20), or change what `next-entry` hands out.

## Contracts touched

No invariant has to change. The map in `AGENTS.md` is edited where it stops being true.

- **Only `inbox-commit` commits the register on its own, on the base branch.** Kept. Close and `retro-commit` still commit it inside their own commits.
- **Close's filing is inside the `Close` commit, under `_main_lock()`.** Kept, and `retro-commit` now takes the lock too, since it rewrites the register itself.
- **Writes before a WAIT.** No new exception. The edit file is written after the yes.
- **Narrow `allowed-tools`.** Two skills lose `Edit`. The one new grant, `sdlc.py entries *`, only reads. It is not called `register`, because 2026-12-24-21 plans a `register --to github` that writes, which a `register *` rule would let run without asking.
- **Modules loaded by path.** `register_file.py` joins the bound modules, and `tests/test_modules.py` holds its line with `sdlc.py`. Its docstring is its contract.
- **Close, the push and the lock are apart so `[review] sensitive` can name them.** The code leaving `closing.py` stays named, by R22.
- **Release, publish and measuring never read the register.** Untouched, and its test still runs. `fix_trailers()` reads history and stays as it is.
- **Design notes are named only by listed code.** The backend never names them.
- **The scripts run on Windows.** The new module writes with `newline="\n"` and compares paths as POSIX. The operation tests are marked `portable`.
- **`AGENTS.md`'s *Architecture* is at its 400-line cap now.** Every line added there replaces one.

## Alternatives rejected

- **A new filing command beside `inbox-commit`.** It would be a second committer with the same refusals, lock and message to keep in step. Widening the one there leaves its permission rule, its place in the maps and the idea case's grader as they are.
- **Flags for each operation, with only the entry in a file.** A batch (`--themes`, a re-rank, a report's bugs) would need a list of flags and several files, and a theme's text would sit on a command line.
- **The entry's text on standard input.** It needs a heredoc in the skill's bash, which an `allowed-tools` rule can't match precisely.
- **The edit file in the git common dir**, where triage's questions go. One fixed name there could be overwritten by another session between the yes and the commit. The reports folder is already where the filing skills write.
- **One operation called "write this entry".** See *The edit file*: two sessions with one id would overwrite each other in silence.
- **A separate `Retag` operation.** It saves the model a few lines, but the script would build text the person hadn't seen. An update writes exactly what was shown.
- **A check that an entry hasn't changed since the skill read it.** An update names one entry, the person sees its whole new text, and git keeps the old one. The rare clash doesn't earn another value to pass around.
- **The interface inside `sdlc.py`.** The next backend would then grow the largest file in the repo, and `[review] sensitive` couldn't name the register's code.
- **Removing instead of adding.** The hand edits exist because no command writes an entry, so there is nothing underneath to take away first. What can go does: the skills' layout rules, filing by id from a worktree, and two of the three text editors.
- **An uncommitted register per developer, or one on its own branch.** Both were weighed for pull request repos and turned down. The first leaves durability, visibility and a team's triage and retrospective unsolved; the second was too unusual and complicated.
- **Moving the factory's own readers of `inbox.md` now.** They are separate copies of the parsing in `factory.py` and `autopilot.py`, and `factory.py` can't load `sdlc.py`. Routing them through `sdlc.py entries` adds a process per read and touches autopilot, for no gain until a second backend exists.

## Verification

Run unattended:

```sh
uv run --group dev pytest -q tests/test_register_edits.py tests/test_register_lands.py \
  tests/test_bugs.py tests/test_output_checks.py tests/test_retro.py tests/test_pull_request.py
uv run --group dev pytest -q tests/test_skills.py tests/test_modules.py tests/test_feature_map.py
uv run --group dev pytest -q -m portable
./check.sh
```

Healthy output is every test passing, `./check.sh` exiting 0, and each `checks.md` section (R20 to R23) exiting 0. `tests/test_adoption.py`, inside the gate, still takes a bare repo from `new` to `close`.

For the person, not a requirement's check:

- `sdlc.py run-cases` for the idea skill, a paid run. Its graders should still see the question asked and nothing written before the yes.
- One idea filed from a change's worktree, in a session started with `claude --plugin-dir` on the change's checkout. The commit should be `File <id>` on the base branch, with both checkouts clean and no permission prompt beyond the ones filing gives today.
- The four skills' token counts in the next retrospective, against the last one's (O7).

