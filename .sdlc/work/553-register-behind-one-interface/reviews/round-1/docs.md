VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:779: the edited line says `inbox.md` (a host's template) replaces what the register starts as "when the first entry is filed in a repo with none". That isn't so for close. `register_plan()` calls `plan(landing=True)`, and `register_file.plan()` skips the template in a landing (`if was is None and edits["file"] and not landing`), so held entries filed by close start a register with no heading. Edit: "when `inbox-commit --from` or `retro-commit --from` files the first entry in a repo with none (close, filing a change's held entries, starts it with no template)".
- CHANGE: [context] docs/REFERENCE.md:1244: it says `/sdlc:idea --themes` proposes themes "from the main checkout". This diff removes that restriction from `skills/idea/SKILL.md`, and `Set` lines now work from any checkout. Edit: replace "behind a single approval, from the main checkout, and commits them" with "behind a single approval, from any checkout, and commits them in the main checkout".
- CHANGE: [context] AGENTS.md:280: "The current register is read and changed through one interface, the backend `register_of()` names" is false for the factory. `factory.py` and `autopilot.py` read `.sdlc/work/inbox.md` with their own parsing, and `train.py`'s `drop_entries()` rewrites a checkout's copy directly. A second backend written on this sentence would miss them. Edit: "`sdlc.py` reads and changes the current register through one interface, … (the factory still reads the file itself, and a train's `drop_entries()` edits it)".
- CHANGE: [context] docs/CONTRIBUTING.md:387: the new row calls `scripts/register_file.py` "the one code that reads or writes it", but the factory's scripts read the file, and `train.py` writes it. Edit: "the one code in `scripts/` that reads or writes it (the factory's scripts have their own readers, and a train's `drop_entries()` edits it)".
- CHANGE: [context] docs/REFERENCE.md:1089: "The code reaches the inbox through one interface, `register_of()` in `sdlc.py`" has the same overstatement. Edit: "`sdlc.py` reaches the inbox through one interface, `register_of()`, whose one backend today is `scripts/register_file.py`; the factory's scripts still read the file themselves."
- PREEXISTING: [context] docs/REFERENCE.md:1230: it says a change's `idea:` seeds and taken-in nits are deleted by ship ("and ship deletes each"). Close deletes them, in the `Close` commit. `notes.md`'s unticked line lists other places with the same error but not this one.
- FINDING: The spec says the factory reaches the register through close, and its constraint says no caller but the file backend touches `inbox.md`'s bytes. `plugins/factory/scripts/train.py` `drop_entries()` (used near line 2313) edits the file itself, and R12's test covers only `scripts/`. So 2026-12-24-18's second backend would need factory edits too, despite R13. I did not check which checkout the train edits in every path.

## Notes

- NIT: docs/REFERENCE.md:1079: "two operations on one id" is refused, but several `Set` lines on different keys of one id are accepted {docs S low}

**Done well:** the new *Filing, changing and retiring an entry* section gives the edit file's shape once, with a table of what each line does. It matches `edit_file()` and `register_file.py` on the refusals, the undo and the removal of the edit file. The false "ship deletes a fixed bug" wording is corrected in REFERENCE, `bug` and `intent`.

**Read:**
- `intent.md`, `spec.md`, `plan.md`, `decisions.md`, `notes.md` and the round-1 build and gate records.
- The diff of `scripts/`, `skills/`, `docs/`, `AGENTS.md` and `.sdlc/config.toml`, and `scripts/register_file.py`.
- The affected parts of the four named docs, found by `git grep`, not each doc end to end.
- The factory scripts' register readers and writer.

**Commands:** `git status`, `git diff`, `git grep`, `grep` and `sed`. The first command exited 75 (no slot) and ran on the retry. I did not run the gate or any tests.
