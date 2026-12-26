
**Settled from the code**
- **Open changes' entries get issues too.** An idea or bug an open change is building gets its own issue like any other. Close then retires it on issues (`_retire()`, closed as completed with `taken`). Leaving it in the file would make it vanish on the move, and a drop would lose it, since a dropped change's seed is only "open again" while the register holds it. 585's adoption only applies at `new --seed`, so an already-open change keeps its own number.
- **`inbox-commit` can't land between the filing and the commit.** The move holds `_main_lock()` from the fresh read to the commit. The lock is reentrant, and `inbox-commit` and close both take it, so neither can land in between. In pr mode the gap is covered by the key and the rerun's sync (R4, R12).
- **Notes stay local unless you say otherwise.** Nothing posts them, and `seed_notes()` falls back to the local file on issues so they're still read (R14). Still yours: whether you want a later step that posts named notes on their issues.

**Your decisions**
- **Which skill asks.** I designed it as `/sdlc:setup register`. Setup is where repo configuration changes, it already commits config behind its one yes, it is already in `AGENTS.md`'s list of writing skills, and 2026-12-24-25 plans to put the pr switch there too.
  - A skill of its own would be simpler to read but adds a description to every session.
  - `/sdlc:idea` would blur its "file one seed" job.
  - Choosing either changes only R15 and the skill files.
- **The intent misdescribes setup and the move's commit.** The intent says `/sdlc:setup` "already asks about `[register]`". It doesn't: neither setup's skill nor its side files mention the backend. And `setup_writable()` isn't the path here, because the move commits through its own command.
- **A file left behind on a repo already on issues.** Following the intent, the move refuses a repo already on issues. A host that set the key by hand and left `inbox.md` behind gets this way on: set `[register] backend` back to `"file"`, then run the move. Entries filed on issues meanwhile are kept as `already`. The alternative: the move also handles that case directly, committing only the file's removal. That means one fewer manual step for that host, at the cost of a second branch in the command.
- **How a retirement during the pull request is worded.** An entry removed from the file while the move is proposed is retired on GitHub, closed as not planned, with a comment naming the base branch's commit that removed it. Its exact reason word isn't carried over. Say if you want the reason read from that commit's `Reason`/`Sdlc-Retired:` lines instead.
- **Contract edits.** R16 changes `AGENTS.md`'s *Only the named steps push* (a register move's branch joins `RECORD_BRANCH_RE`) and *The register* (the move's commit). Both are policy edits, made on purpose.
- **Nits.** The prompt offered none and the intent names none, so none is taken in. No design notes were named.
