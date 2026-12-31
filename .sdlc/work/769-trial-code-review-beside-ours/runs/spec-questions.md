
Resolved, from the code:
- **How a reach into the change's worktree is noticed** (the notes' "747 and 752 changed this"). Since 747, every non-editing session is watched by `session_moves()`, and a move is a stop only the person clears. So R7 reuses that and adds no stop of its own. The first draft's own before-and-after check of the change's worktree and branch is gone; only the scratch's comparison stays. 752 made `parse_costs()` the one parser, which is where nit 2026-12-31-14 comes from.
- **Where the trial's files go.** They go under `runs/`, not `build/round-1.*.md`, because readers glob `round-*.md`. 747's finished mark avoids `.md` for the same reason.
- **The per-command hold.** The `/code-review` session holds its weight whole (`whole=True`). The per-command wrapper runs inside the session's directory, which would be the scratch, and nothing shows it would find the change's records there.
- **The `Security` and `Ungraded` tags** are stripped before pooling, since they would tell the arbiter the source.
- **Effort.** `[effort]` already gives the code reviewer and the arbiter `medium`. The spec pins `medium` for all three trial sessions, so an `[effort]` edit can't move the trial without restarting the count.
- **Counting the trial's figures with `land = "pr"`.** It works: this repo lands by rebase merge, which keeps each `Close` on the first-parent line that `closes()` walks.
- **Dropped changes' spend.** With `land = "pr"`, a drop leaves no `Drop` commit to read, so once a dropped change's folder is gone its spend can't be read. The report counts such changes rather than guessing.
- **The intent's open questions.** The spec follows each recommendation: a `spec` mark, shown at the landing and never sent to rework or counted false; only these two reviewers' findings marked; round 1 alone; figures in the committed run records, read from history. Each is still the person's call. The other choices would mean: counting `spec` as false, which makes a reviewer that flags a wrong spec look worse; grading the other reviewers too, which costs more arbiter time and figures no decision needs; or counting round 2, which would mix in code the first round's fixes already changed.

Notes and nits, accounted for:
- **Nit taken in:** 2026-12-31-14 (`cost_rows()`). It costs S, its path is `factory.py`, which this design edits, and the trial adds a new reader of `costs.jsonl`. It is R22. No other nit was offered.
- **A disagreement between the notes and the intent.** The intent says a `/code-review` that "changes a file" never stops the change. The notes say one that reaches the change's own worktree or branch stops it. I read the intent's "changes a file" as a write where `/code-review` runs, the scratch, which R7 and R9 treat as a failed attempt, never a stop. A move in the change's own worktree stays the stop 747 makes for every reviewer that may not edit, because going on would build on files nobody checked. If you meant the intent's words to cover that too, the alternative is to restore by the UNDO lines and go on, which changes 747's rule that only the person restores what moved. That is your call.
- **The blind judge** (notes: no agent, no `--judge`, no paid path). Taken: R18 prints the sample, and judging is in Verification. The arbiter check's "the trial must count false findings from the blind sample too" is left to the judging session: the intent asks only for the sample and the reminder. A `--judged <file>` reader would let `trial` compute the disagreement and the false rate itself, at the cost of more temporary code. Say if you want it.
- **Escapes** (notes: counted, but too late to decide on). Taken as a line in the report, never part of the result (R16).
- **FEATURES.md's overlap citing the trial's result** (notes, looked up). Left for the later change that acts on the result. Until then the overlap stays `(keep)`.
- **The notes' other decisions** are requirements: the fixtures from the saved replies with no precondition, `/code-review medium`, an unfinished second look as a failed attempt retried once, Opus for the arbiter, `minor` to `notes.md`, the $150 limit, and the keep rule.
- **Every file the notes name was read:** the five saved replies and the first spec draft. The spec names the replies' ignored folder by its path in the repo, so the builder can find them. Nothing from outside the repo is copied in.

Left for you:
- **The `spec` mark, the other reviewers' findings, round 2, and where the figures live** (above): the spec follows the intent's recommendations.
- **The worktree-move reading** (above).
- **Whether `trial` should also read the blind judge's marks** (`--judged`).
