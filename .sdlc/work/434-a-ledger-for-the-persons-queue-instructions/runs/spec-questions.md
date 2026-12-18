
Resolved from the code:
- Should the landing refuse to release a change a line names, or only name it? It only names it (R11, R12). The intent's constraint says the ledger "never acts by itself", and `hold`/`depends_on:` already stop a run.
- Does status put an open line under *Needs you* or a section of its own? A section of its own, *Your instructions* (R8). In `needs_of()`/`column()`, *Needs you* means a step waits on the person, and a standing note would always show there. This is a call about presentation, so say if you want it under *Needs you* instead.

Left for you:
- **Where the ledger lives.** The spec designs for the git common dir: there's no commit and no branch, it sits beside the train state, and it isn't in history or other clones. The alternative is a committed `.sdlc/work/supervisor.md` on the base branch, committed alone. That keeps the lines in history and in every clone, but it needs a new committing path beside `inbox-commit`, under `_main_lock()`, and every `instruct` makes a commit on the base branch. Choosing that changes R1, R5, R6 and R18 and the *Contracts* entry on the common dir.
- **Which conditions a line takes.** The spec has `lands:<NNN>` and `said` only. Adding "until seed X is opened" means matching a seed id to the change opened from it (`idea:` in its intent), in both `factory.py` and the pinned core copy. That's possible, but it widens R6 and R10.
- **Autopilot.** It neither reads nor writes the ledger here. Having it hold on an open line naming a change would make the ledger act, against the intent's constraint, so that would be a separate change.

Nits:
- Took 2026-12-17-21 (S, `plugins/factory/scripts/landing.py`, which this design edits in `released_by()`) as R16.
- Took 2026-12-18-2 (S, `docs/REFERENCE.md`, which this design edits for the ledger) as R17.
- No offered nit was left out.
