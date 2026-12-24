---
id: 553
slug: register-behind-one-interface
tier: 2
impact: minor
stage: shipped
created: 2026-12-24
opened: 2026-12-24T13:19Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-24-17
depends_on: []
serves: [O7]
origin: self
---

# 553 — The register behind one interface, filed through the script

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Every reader of the register already goes through one function, `inbox_entries()` in
`scripts/sdlc.py`, but its writers don't. `/sdlc:idea`, `/sdlc:bug` and `/sdlc:triage` each tell
the model to `Edit` `.sdlc/work/inbox.md` itself: append an entry after the last one, delete one
from its heading to the line before the next `## `, change a heading in place, add a
`Theme:` line after the last `Key: value` line, or add an issue to an `Issue:` line. `/sdlc:retro`
does the same for its `Priority:` and `Theme:` lines and its new seeds. Only then does
`sdlc.py inbox-commit` check what the model wrote (`entry_problems()`) and commit it. Close is the
one writer already in the script: `register_plan()` in `scripts/closing.py` files and retires what
a change's `entries.md` holds, inside its `Close` commit.

So the register's shape is a contract the script reads but four skills write by hand, in prose
each repeats, and a session filing by hand has to know rules the parse imposes (no body line may
start with `#` or `Word:`) that no skill states. And the register can only ever be a file:
the person decided on 2026-12-24 that a repo landing through pull requests keeps its seeds as
GitHub issues (2026-12-24-18), which needs one place that files, edits, retires and retags an
entry, whatever holds it. That place doesn't exist yet.

## Outcome

- One `sdlc.py` command files, edits, retires and retags a register entry, and sets its
  `Priority:`, `Theme:` and `Issue:` lines, from text the skill writes to a file (never on a
  command line), and commits it as `inbox-commit` does today: same subjects, trailers, refusals and
  lock, on the base branch in the main checkout, or from a change's worktree into the main
  checkout's register.
- `/sdlc:idea`, `/sdlc:bug`, `/sdlc:triage` and `/sdlc:retro` no longer `Edit` the register: no
  step in their `SKILL.md` names `Edit` on it, and `tests/test_skills.py` fails a skill that does.
  Their WAITs ask the same questions and approve the same writes.
- Close's register step and the factory's landing reach the register through the same interface
  as the skills, so a second backend is a second implementation of one interface, not five edits.
- A register written this way reads back the same through `inbox_entries()`, byte for byte where
  nothing changed, and `tests/` pin each operation on a file register.
- The four skills' prose about the register's layout is gone, so their tokens fall.
- **Moves O7:** the tokens of `idea`, `bug`, `triage` and `retro` fall at the next release, and
  the register's layout is said in one place, the script.

## Adds or removes

Adds one command (or widens `inbox-commit`) and an interface between the register's callers and
the file. Removes the four skills' hand-editing steps and the layout rules they repeat. No
behaviour changes for a host: the file register writes the same bytes and commits the same
commits. Removing something underneath wouldn't do instead: the skills edit by hand because no
command writes an entry, and a second backend can't be reached by `Edit` at all.

## Affected

- **Area:** the register: its writers in `scripts/sdlc.py` and `scripts/closing.py`, and the
  skills that file into it.
- **Files & components:** `scripts/sdlc.py` (`cmd_inbox_commit()`, `inbox_entries()`,
  `entry_problems()`, `next_entry_ids()`), `scripts/closing.py` (`register_plan()`,
  `_close_commit()`), `skills/idea/SKILL.md`, `skills/bug/SKILL.md`, `skills/triage/SKILL.md`,
  `skills/retro/SKILL.md`, `plugins/factory/scripts/landing.py` (where it holds entries),
  `tests/test_skills.py`, `tests/test_output_checks.py`, `docs/REFERENCE.md`, `AGENTS.md`'s
  *The register* paragraph.
- **Downstream:** every host's register and its history: `retro` reads `File`, `Retire` and
  `Update` commits and their trailers, `status` and the board read entries, close files held ones.
  A host's register must read the same after this change as before it.
- **Contracts:** the register is committed only by `inbox-commit` and close
  (`test_release_publish_and_measuring_never_read_the_register`, `FILED_NOTES`); close's filing
  stays inside the `Close` commit under `_main_lock()`; every write before a skill's WAIT stays
  named; `allowed-tools` rules per command; the `.sdlc/work/` layout (always Tier 2).

## Constraints

- A file register is written and committed exactly as today: the same subjects (`File`, `Retire`,
  `Update`, `Triage #N`), the same `Sdlc-Retired:` and `Sdlc-Triaged:` trailers, the same
  refusals, found before anything is written.
- Nothing is written before a skill's yes; the entry's text reaches the script in a file, never on
  a command line, and the skill's WAIT shows it exactly as the script will write it.
- Close keeps filing and retiring held entries inside its `Close` commit, under `_main_lock()`,
  and a rerun files nothing twice.
- The interface must not presume a file: no caller reads or writes `inbox.md`'s bytes but the
  file backend, so 2026-12-24-18 adds GitHub issues without touching a skill.

## Open questions

- ~~A new command beside `inbox-commit`, or `inbox-commit` widened to take the operation and the
  entry's text?~~ Resolved: widened, `inbox-commit --from <file>`, one committer (spec R1, R16).
- ~~What file shape carries the entry and the operation?~~ Resolved: one edit file per run, in
  `entries.md`'s shape plus `Update` and `Set` lines (spec, *The edit file*).
- ~~Does `/sdlc:idea --themes` and retro's re-rank go through the same command as one batch?~~
  Resolved: yes; `--themes` is one `inbox-commit --from`, the re-rank `retro-commit --from` (R3, R15).
- ~~Where does the interface live?~~ Resolved: `scripts/register_file.py`, loaded by path and
  chosen by `register_of()`, so a backend is a sibling file (R12, R13).
