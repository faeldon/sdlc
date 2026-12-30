VERDICT: PASS

No code changed, so the end-to-end path here is documentation only. I ran no `checks.md` command. I did read each section against the diff.

## Notes

I read all seven `checks.md` sections against the code as it stands. I expect all seven to pass:
1. **`worktree` entry marks `flag:--worktree` keep:** I expect a pass. `docs/FEATURES.md` now reads "…stays clean. Overlaps: `flag:--worktree` (keep). Specified: `guide/process.md`", which matches the regex.
2. **Autopilot entry marks `command:schedule` keep:** I expect a pass. The entry reads "Overlaps: `command:schedule` (keep). Specified: `plugins/factory/skills/autopilot/SKILL.md`".
3. **Neither marker left `unevaluated`:** I expect a pass. The diff changes both, and `command:ship` and `command:steward` stay unevaluated, as the intent requires.
4. **Reference paragraph:** I expect a pass. `docs/REFERENCE.md` has "**Beside `claude --worktree`** (697)".
5. **Factory README paragraph:** I expect a pass. `plugins/factory/README.md` has "**Why autopilot runs here, not on a schedule** (697)".
6. **Worktree verdict:** I expect a pass. `evaluation.md` has "## Verdict: a change's worktree" followed by "**Keep.**".
7. **Autopilot verdict:** I expect a pass. `evaluation.md` has "## Verdict: autopilot" followed by "**Keep.**".

I did not run the gate. `build/round-1.gate.md` records `GATE: PASS` (`./check.sh --round --remote`, exit 0, Scope: round).

The intent's other outcomes are met:
- The new REFERENCE and README paragraphs state the figures it asks for: two runs, $8.72 and $23.76, seven changes opened, none landed.
- The unknowns are written as unknown: whether the sweep reaches a change's worktree, and the `.worktreeinclude` gap.
- `notes.md` holds three seeds. All three are already ticked and filed as seeds 2026-12-31-3, -4 and -5.

The working tree has uncommitted changes under the change's `runs/` and `build/land-accept.md`. These are factory bookkeeping, not part of the change.

## Evidence

- **Commands run:**
  - `git diff 5e00ec14…HEAD --stat`.
  - `git diff` of `docs` and `plugins`.
  - A grep for the verdict headings in `evaluation.md`.
  - `sed` on the verdict section.
  - A `cat` of the gate record and `notes.md`.
  - `git status`.
  - One `sdlc.py overlaps` call, a subcommand I guessed. It doesn't exist and exited with a usage error, which changes nothing.
- **What the diff showed:** the two `FEATURES.md` markers moved from `unevaluated` to `keep`. The two paragraphs were added in the spots the intent names. REFERENCE.md puts its paragraph beside the worktree text, and the factory README puts its paragraph in the autopilot section. Both state the evaluation's claims and cite 697. The evaluation's two verdict sections end each half with **Keep.**, as the intent expected.
- **No code touched:** the changed files are the three docs, the change's own folder, and its records.
