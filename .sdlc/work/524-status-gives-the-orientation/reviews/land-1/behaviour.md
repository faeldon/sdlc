VERDICT: PASS

- PREEXISTING: scripts/sdlc.py:14192: while a landing train's loop is running, a member it has already committed still reads `→ /sdlc-factory:land NNN` under `■ Landing`; in this worktree 524 and 529 both did, just above `■ Train` saying `its loop is running`

## Notes

**What I ran.** The end-to-end path is `sdlc.py status`, run on the rebased build in two places: this worktree, and a scratch repo. The scratch repo came from an earlier round's script, with its own `HOME`, three factory changes at `build` with no `runs/owed.md`, and a hand-written train state.

- **Factory line:** `■ Factory: enabled` is the second line when the factory is enabled, here and in the scratch repo, and is absent with no settings.
- **Disabled:** "factory" appears three times, all in the `/sdlc-factory:build NNN` commands of changes that have a `runs/` folder. R2's condition excludes that case.
- **Stalled:** all three scratch changes are listed at `gate`, each with its command, and `--json` agrees.
- **Train:** the scratch `■ Train: 3` shows landed, put back and the live change, then `no loop runs it: /sdlc-factory:land 001`. `--json` matches, and a garbled state file leaves the section out. This worktree's live train shows 524 `at review`, 529 `at wait: close after 524-status-gives-the-orientation`, and `its loop is running`.
- **Read-only:** the scratch tree was unchanged across the `status` runs.

The three named skill tests passed (47 cases). The change folder holds no gate record for this landing round that I found. The latest is `build/round-2.gate.md` (PASS, round scope), from before the rebase. `build/land-accept.md` attempt 3 records the train's own `accept` as PASS on this commit's build.

**On the PREEXISTING line.** This change didn't touch that line's code; the new Train section only puts the two side by side. The new `factory.md` says to wait while a train's loop is running, but that sentence sits under the advice for Ready changes.

**`checks.md`.** I read each section against the files and ran none. I expect all seven to exit 0.

| Section | Expected | Why |
|---|---|---|
| The report's layout | pass | Step 3 has the three part names in order, the rule between them, "Each leads with the exact command" and the board-columns sentence. |
| The order of picks | pass | Picks 1 to 9 are in order, and the landing exemption is worded as required in Step 1, Step 3 and `factory.md`. |
| A patch round is a wait | pass | Both sentences are in `SKILL.md`. |
| The side file | pass | The condition sits within 60 characters of `factory.md`, and the required phrases are in the side file. |
| Still one call | pass | There is one `status` call, the diff leaves the `Bash(...)` rules alone, and neither skill file runs `factory.py`. |
| One layout | pass | *The update* names `/sdlc:status`'s report, both skill files and `sdlc-path`, with none of the banned layout words. The diff doesn't touch `hooks.json`. |
| The docs | pass | The REFERENCE and AGENTS strings are in the diff, and both old phrases are gone from `README.md` and `docs/FEATURES.md`. |

**Not run.** The three `/sdlc:status` sessions in the spec's Verification need a model session, so they remain the person's. I checked the skill's report step by reading it only.

## Evidence

```
$ bash /tmp/b524.Zveybd/e2e.sh
$ uv run --quiet --script scripts/sdlc.py status
$ uv run --group dev pytest -q -n 2 tests/test_skills.py::test_a_skill_s_side_files_are_named_by_it_and_hold_no_gate tests/test_skills.py::test_skills_run_the_script_through_uv tests/test_skills.py::test_status_reads_next_up_s_two_groups
```
