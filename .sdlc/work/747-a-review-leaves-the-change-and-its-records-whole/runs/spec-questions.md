
Resolved:
- **Open question 3 (how a reviewer gets the old code).** A command it runs: `git archive` of the
  fork commit into a `mktemp -d` folder, from a new `before` prompt part (R8). Most sessions never
  need it, and R9 proves a git command there can't reach the worktree. I resolved this as a design
  trade-off; say if you'd rather the script made the folder.
- **Open question 4 (restart and upgrade).** They get the same mark (R14). `agent_findings()`
  already files the complete rounds of an earlier run (its docstring names a restart's and an
  upgrade's rounds), and today an upgrade to full depth drops a finished light round's findings
  the same way a joining reviewer does.
- **Open question 1 (what happens when something moved).** Designed on the intent's
  recommendation: the run stops, naming the paths and the undo commands for the person to run
  (R2, R3, R5). The other choice, putting things back by script, could throw away work made in the
  worktree meanwhile. Confirm or overturn this with your yes.
- **Which agents are watched.** Only `SHELL_ROLES` (R7). The approver, marshal, spec-writer and the
  UI and UX reviewers have only Read, Grep and Glob, so they can't move anything. The pin test
  adds the check to any role that gains a shell.

Left for the person:
- **Open question 2: refuse writing git commands before they run?** Recommended: yes, as a second
  guard, through `--disallowedTools` rules on the review sessions' `claude` argv (`git stash`,
  `checkout`, `restore`, `reset`, `switch`, `add`, `rm`, `commit` and the like). It would catch a
  `git stash` followed by `git stash pop`, which R1's check can't see. But rules match how a
  command is written (`git -C <dir> stash` slips past), and I haven't confirmed that deny rules
  hold under every `[factory] mode` a host may set. So I left it out of the requirements rather
  than claim a guard I can't test here. Saying yes adds one requirement: the argv carries the
  rules for `SHELL_ROLES`, and a test pins them.
- **Noise.** A reviewer command that rewrites a tracked or non-ignored file as a side effect (a
  lock file, a build output) will now stop the run. That is a real change to what would land, but
  it can be a surprise in a host. The alternative is to report such moves without stopping, which
  would also let the stash case through.
- **The landing's own writes of `decisions.md`** (`_see_findings()`, `_see_settled()`, and
  `_dispose()`'s ticks) don't take the new lock. They run inside the landing, where `tell` is
  refused, and locking them means editing `landing.py`, a sensitive path the intent didn't name.
  Say if you want them in.

Nits:
- **2026-12-30-46: taken in** (R16). The intent names it, it costs S, and the design edits
  `panel_reading()`.
- **2026-12-30-70: left** (a carried default that supersedes a reviewer's is shown at landing
  without naming that reviewer; S, med, `landing.py`). This design doesn't edit `landing.py`, and
  the nit isn't this change's theme.

Design notes: every point in the notes is taken.
- Prose alone won't fix it: R1–R3 add the check, and R8 adds only the missing way.
- Copying the worktree isn't safe: R8 says so in the prompt, and it is under Alternatives
  rejected.
- `worktree_tree()` for the files, with a separate index reading: R1.
- Side-by-side reviewers can't always be told apart: R2's `RUNNING:` and `RAN:` lines, which name
  no mover.
- `git archive` into a scratch folder: R8 and R9.
- Stopping with the undo named: R3, and open question 1 above.

The seed entry (not the notes) says the record should "name the reviewer if either moved". The
intent says it should never blame one it can't name. The intent wins: the record names who was
running and what each ran, and never who moved anything. The notes name no image or other file, so
nothing went unread.
