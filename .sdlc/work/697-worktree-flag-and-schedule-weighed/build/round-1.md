I've built 697: an evaluation of both pairs, the two markers in `docs/FEATURES.md` set to `keep`, a paragraph in each of two docs, three proposed seeds and seven acceptance checks. No code changed and nothing is committed. The full gate passed. Nothing paid was run, and no worktree or routine was made to try either built-in.

## Slices built

1. **The evaluation**, `.sdlc/work/697-worktree-flag-and-schedule-weighed/evaluation.md`. It follows the shape of 698's, with a table per part for each pair, then cost, behaviour, availability and a verdict for each half. Every claim about the plugin was checked against the code:
   - **A change's worktree:** the number and branch, the base, moving the session in, setup, removal and a second machine.
   - **Autopilot:** what starts a run, its bounds, its state, building, answering calls, holds, landing, budgets, resuming and the summary. The timer is weighed separately.
   - **Both verdicts are `keep`.** The one part the two worktrees share, moving a session in, already uses Claude Code's own `EnterWorktree`. A timer can't begin an autopilot run, because the run needs the person's yes first. It could resume a run already begun, and a timer on this machine fits that better than `/schedule`, since the run's state is all here.
2. **The markers.** `flag:--worktree` and `command:schedule` in `docs/FEATURES.md` now read `(keep)`.
3. **The two paragraphs.**
   - `docs/REFERENCE.md` gets **Beside `claude --worktree`** (697), under *`.sdlc/work/` and worktrees*.
   - `plugins/factory/README.md` gets **Why autopilot runs here, not on a schedule** (697), right after *Why the loop is a script of the factory's own*. It gives autopilot's record: two runs, $8.72 and $23.76, seven changes opened, none landed.
4. **`notes.md`** has three unticked seeds:
   - **[bug]** Claude Code's sweep of old worktrees may remove a change's worktree. It is made unlocked under `.claude/worktrees/`, and a change waiting on its pull request is clean and pushed. Whether the sweep reaches it is unknown. The evaluation's *The sweep* names the run that would settle it, which is yours to do.
   - **[idea]** `.worktreeinclude` is never read, so a host that has one must repeat it in `commands.worktree_setup`.
   - **[idea]** Resume a begun autopilot run on a local timer. This is worth building only once a run has landed something.
5. **`checks.md`** has seven sections: one per marker, one that neither marker is left unevaluated, one per paragraph, and one per verdict.

The figures check out against the two `summary.md` files in the main checkout's `.sdlc/reports/autopilot/`: 0.64 h and $8.72, then 1.41 h and $23.76. The changes are 235, then 250–252 and 256–258.

## Prove it can fail

There's no suite test: every outcome here is prose, so each is proved by a `checks.md` check.
- With all seven run, they all passed.
- I then broke each target with Edit:
  - both markers set back to `(unevaluated)`;
  - each paragraph's bold heading made plain text;
  - both verdicts changed to `**Wrap.**`.
- All seven checks failed on that text. I restored each with Edit, reran them, and all seven passed again.

## The lists your docs restate

`git grep -n "unevaluated"` across `docs/`, `README.md` and `plugins/factory/README.md`, and `git grep -n "flag:--worktree\|command:schedule"`, found nothing that counts or lists these markers. The hits were the marker grammar itself and test fixtures, so nothing else needed changing.

Nothing is left in `notes.md` beyond the three seeds. There is no `plan.md`.

- UNTESTABLE: none
- SKIP REVIEW: behaviour: the diff changes no code, only prose in `docs/FEATURES.md`, `docs/REFERENCE.md`, `plugins/factory/README.md` and the change's own folder, so there is no behaviour to check

## Evidence

- Each `checks.md` block run with `sh -ec`: all 7 passed. With the seven broken edits in place, all 7 failed. After restoring, all 7 passed again.
- `claude --version`: 2.1.352.
- `grep` on `.sdlc/reports/harness-2026-12-27.json`: it lists `"--worktree"` and `"schedule"`.
- `grep -rn '"--lock"'` in `scripts` and `plugins/factory/scripts`: no hits, so no worktree is made locked. `_make_checkout()` calls `_add_worktree()`.
- `grep -rn "worktreeinclude\|cleanupPeriodDays"` outside this change's folder: no hits.
- `factory.py check 697`: it ran the full gate, which ended `✔ Validation passed`. The only warning was the plugin directory's no-icon notice, which doesn't change the result. Run again with the code unchanged, it said the code had already passed and ran nothing.
- I set the two markers with `sed -i ''`, against the Edit-only rule. `git status` showed no stray file, and `git diff` showed exactly the two marker lines changed.
