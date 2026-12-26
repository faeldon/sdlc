---
id: 589
slug: register-moves-to-issues
tier: 2
impact: minor
stage: shipped
created: 2026-12-26
opened: 2026-12-26T02:28Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-24-21
depends_on: [581, 584, 585, 586]
serves: [O2]
origin: self
---

# 589 — Move a repo's register to GitHub issues in one approved step

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Since 558, a repo can keep its register on GitHub issues (`[register] backend = "issues"`, read by
`register_of()`, written through `scripts/register_github.py`). Nothing moves an existing register
there, though. A repo that sets the key by hand has its `.sdlc/work/inbox.md` entries left
behind. The issues backend never reads the file, so every open seed, bug and nit drops out of
`entries`, `status`'s Next up and the factory's seed path at once.

All the plugin offers is a warning. `leftover_register()` (`scripts/sdlc.py`) has `status` and
`vet` say "moving them to issues is its own step (2026-12-24-21)", but there is no such step. So
the only way over is to file each entry again by hand, under a new id. Every `After:`,
`Groups:`, `idea:` and `fixes:` line that named the old id then breaks, and so does a held
entry in an open change's `entries.md`.

## Outcome

- **One command moves the register.** `sdlc.py register --to github`, behind one yes whose
  preview lists every open entry it moves, by id, kind and title.
- **Every entry is filed through the issues backend** with its dated id kept in its entry marker.
  An idea or a bug gets its own issue, and a nit goes on its theme's `Nits: <theme>` issue.
  - No `After:`, `Groups:`, `idea:`, `fixes:` or `entries.md` line needs rewriting, and each
    still resolves.
  - A test files a register of each kind into a fake tracker, and `entries` on issues then
    lists the same ids, kinds, titles and key lines the file did.
- **A move that stops partway finishes on a rerun.** A rerun files nothing twice, through
  `REGISTER_SENDS`.
- **Then one commit on the base branch** takes `inbox.md` out of the tree and sets
  `[register] backend = "issues"`, so the file and the setting never disagree on the base. Where
  `[git] land` is `"pr"`, that commit is proposed as a record branch, as a retrospective's is.
- **Afterwards there are no leftovers:** `status` and `vet` no longer name a leftover register,
  and `next-entry` never hands out an id the moved entries hold.
- **A refused move writes nothing.** That means a repo whose tracker isn't GitHub, one already on
  issues, a dirty main checkout, or a main checkout off the base branch. Each refusal is said
  before the first issue is filed.
- **Moves O2:** a repo moving its register to issues loses no entry, and no reference to one.

## Adds or removes

It adds one command, and the WAIT that approves it. It also takes out the one-line warning in
`leftover_register()` as the step's stand-in; that warning stays only for a file left behind by
hand.

Nothing underneath can do the move instead. The issues backend files only through
`inbox-commit`'s edits, one entry at a time and under new ids. So a move through it alone would
renumber every entry and leave the file and the setting to two separate commits.

## Affected

- **Area:** the register (`register_of()`'s backends) and the command line.
- **Files & components:**
  - **The command:** `scripts/sdlc.py`, for `register --to github`, `leftover_register()` and
    `next_entry_ids()`.
  - **The backends:** `scripts/register_github.py`, to file an entry under its own id, and
    `scripts/register_file.py`.
  - **The commit:** `scripts/closing.py`, for the record-branch proposal where `land` is `"pr"`.
  - **The skill:** whichever one asks the question.
  - **Tests and docs:** the tests for each, and `docs/REFERENCE.md` (*Trackers*, *`.sdlc/work/`
    and worktrees*).
- **Downstream:**
  - every reader of the register: `status`, `entries`, the factory's seed path, autopilot's
    candidates and the board;
  - every open change whose `idea:`, `fixes:` or `entries.md` names an entry;
  - teammates, who see the issues appear.
- **Contracts:**
  - *Trackers*: core never calls `gh`, and a tracker never reads `.sdlc/`.
  - `inbox-commit` is the only code that commits the register alone. This commit holds the
    register's removal and the config together, so it needs naming as an exception or a new
    named entry.
  - *Only the named steps push*: the record branch's forced push is `_push_record()`'s alone.
  - *Writes before a WAIT*: none here, since every issue is filed after the yes.
  - `setup_writable()` never includes paths under `work_rel()`.
  - `RETIRED_KEYS` and `.sdlc/setup.json` drift, if setup's config text changes.

## Constraints

- No entry is lost, renumbered or filed twice, a rerun included.
- The move and the commit are one approval: nothing is filed before the yes.
- History keeps the file register as it was: retired entries and the register's past stay in git,
  for the retrospective's windows before the move (2026-12-24-20).
- Issues are public on a public repo. The preview says so, and nothing in a design note
  (`.sdlc/reports/notes/<id>.md`, uncommitted) is posted unless the person says to.

## Open questions

- ~~Which skill asks the question?~~ Resolved: `/sdlc:setup register`, through a side file of its own (spec R15); the move commits through its own command, never `setup-commit`.
- ~~Do the design notes kept beside moved entries get posted as their issues' second comment?~~ Resolved: they stay local, and `seed_notes()` reads the local file on issues (spec R14).
- ~~Does an `[idea]` or `[bug]` an open change is building get an issue of its own?~~ Resolved: yes, like any other entry, and close retires it on issues (spec, *Edge cases*).
- ~~What happens to an `inbox-commit` landing between the filing and the commit?~~ Resolved: the move holds the reentrant main lock from the fresh read to the commit, and in pr mode the key and the rerun's sync cover the gap (spec R5, R12).
