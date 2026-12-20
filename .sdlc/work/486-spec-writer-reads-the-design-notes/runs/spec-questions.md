
**Resolved:**
- **Where a change's notes live after `open-seed`:** neither of the intent's two options. They go in the change's worktree, at `.sdlc/reports/notes.md`, under a `.sdlc/reports/` that ignores itself:
  - The spec-writer of a change runs in its worktree (`change_root()`, `_claude(argv, root)`), and no agent today reads outside its own checkout.
  - The worktree outlives every later spec run.
  - UI review screenshots already live under the worktree's `.sdlc/reports/` (`shots()`).

  **This departs from the intent's words "in the main checkout",** though the worktree sits under `.claude/worktrees/` inside it. The intent's reasons hold: keyed by the change, not in its folder, still read by a restart, upgrade or released hold. If you want the main checkout's `.sdlc/reports/notes/<NNN-slug>.md` instead, the spec needs either a copy into the worktree before each spec run or an `--add-dir` scope on the session, plus a rule for who removes the file.
- **Does close remove them:** yes, by removing the worktree, which it already does with a plain `git worktree remove`. git refuses that for untracked files, not ignored ones (R11). No core change. Drop does the same.
- **A long notes file in the preview:** the dialog's preview carries one `Design notes: <path> (<n> lines)` line, and the skill shows the notes whole above the dialog, as it shows the draft intent. The 40-line preview keeps the spec's requirements, which are what the yes approves.
- **The `/sdlc:intent` path:** the build and spec skills write notes to `start`'s `notes.path` after `fresh` and before the spec-writer. `start` makes sure the folder ignores itself first, and `agent` refuses a notes file git doesn't ignore.
- **Nits:** none were offered by the prompt, and the intent names none, so none are taken in and there is no `Nits taken in:` line.

**Left for you:**
- **Widening the seed path's named exception** in AGENTS.md's *Writes before a WAIT* to name the notes, and naming the open-change notes as a skill-level write before the WAIT, like the revise line. Approving this spec approves that edit. Say if you'd rather the open-change notes be written only from a seed, which drops R7, R14 and part of R6.
- **Showing the notes whole above the dialog** versus only naming them. Whole costs screen space on long notes. Named-only trusts that you read them as they were written, and then the supervisor's compressions go unchecked, which is the gap this change exists to show.
- **A Tier 1 seed's notes:** this spec hashes, shows and moves them whatever the tier, so a later upgrade to Tier 2 reads them. The alternative is that `start` ignores them for a Tier 1 and they go with the seed folder.
