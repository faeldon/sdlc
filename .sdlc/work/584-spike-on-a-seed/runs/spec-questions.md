
Resolved:

- **Which plugin holds the skill:** the factory, as `/sdlc-factory:spike`. Its seed path, its
  `seed`/`open-seed` helpers and the machine pool are what it uses. Core gains only the read-only
  `sdlc.py branch-figures` and the `seed*` keys close writes. `stage: spike` is unchanged.
- **Where the cost is recorded before a change exists:** in `.sdlc/reports/spikes/<id>/records.jsonl`,
  carried into the change's `runs/spike.jsonl` by `open-seed`. This departs from the intent's
  recommendation (the seed folder), because the seed folder only exists once `seed` has run, and
  notes appended after that never reach the spec-writer (`seed` keeps a `notes.md` already there,
  and `open-seed` refuses notes changed since `start`).
- **How an interactive session is costed:** from its transcripts, by the spike's branch
  (`gitBranch`) since its start, taken at the spike's end, as tokens and minutes. The intent's
  "as the factory reads an agent's cost" doesn't hold: the factory reads a `-p` run's result
  event, which an interactive session doesn't produce, and its transcript has no dollar figure.
- **Where the worktree lives:** `.claude/worktrees/spike-<id>` on branch `sdlc-spike/<id>`. A
  name made of the bare id would match `DIR_RE` and read as change 2026.
- **A spike on an open change:** out of scope; `--begin` refuses it and names `stage: spike`.

Design notes:

- Spike before the spec, not at filing: taken (R14, and R4's seed-folder refusal).
- Its own interactive session, never the supervisor's: taken (R2, R4,
  `disable-model-invocation`).
- A throwaway worktree off the base: taken (R5, R9).
- Slots for its checks: taken for the suite (R7).
- `stage: spike` stays: taken (unchanged, R17's one sentence).
- The ultracode facts: drove the choice of an interactive session (*Alternatives rejected*).
- "A skill, no new agent", the supervisor's own proposal: taken.
- The feasibility spike during the idea phase: **not taken**. This skill needs a filed seed whose
  notes it appends to; a spike before filing has neither. Grilling's own seed (2026-12-26-11) is
  the place for it.
- The notes and the intent don't disagree. The notes name no file or image I couldn't read.

Nits: 2026-12-25-26 (a resumed proposal falling through to `close --approved` on `stale`, in
`landing.py`) is **left**. This design doesn't edit `landing.py`, and the nit isn't this change's
theme. So the Requirements have no `Nits taken in:` line.

Left for the person:

1. **The eleventh write before a WAIT.** `--begin` makes the worktree, branch and state before
   the question, which edits AGENTS.md's list. The alternative is a WAIT at the start, with the
   findings appended unseen or behind a second question.
2. **Slots for the whole spike.** Only the suite, through `spike --check`, holds a slot. The
   session's other commands and its workflow agents hold nothing. To bound them, the person would
   start the session with the factory's per-command wrapper in its environment: a longer start
   command and a key per session, worth it only if spikes run heavy tests in parallel.
3. **A register on GitHub issues.** `--begin` refuses there. Supporting it means posting the
   section to the seed's issue through core's register interface, a public write behind the same
   WAIT.
4. **A spike while a seed folder exists.** It's refused. Appending to the seed folder's
   `notes.md` instead would need `start`'s hashes refreshed. The sibling seed 2026-12-26-11 ("the
   build offers the spike") would want that.
5. **Seeing an open spike.** Nothing in `status` or the board shows one; only `seed`'s refusal and
   `git worktree list` do. A one-line `status` note is cheap if wanted.
6. **The retrospective.** `retro` reads the new keys but doesn't sum `seed_agent` or compare specs
   drafted after a spike against those without (the O3 measure). That comparison is left for when
   changes carry `seed=`.
7. **Records of a seed never built.** `records.jsonl` stays in the ignored `.sdlc/reports/spikes/<id>/`
   after the entry is retired. It's harmless, but nothing removes it.
