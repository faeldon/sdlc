VERDICT: PASS

## Notes

**What I ran.** The end-to-end path is `sdlc.py status` from this worktree. I ran it with last round's scratch script, which builds a fresh scratch repo with its own `HOME`, three factory changes at `build` with no `runs/owed.md`, and a hand-written train state.

- **Factory line:** `■ Factory: enabled` is the second line when the factory is enabled, and absent with no settings.
- **Disabled:** "factory" appears three times, all in the `/sdlc-factory:build NNN` commands of changes that have a `runs/` folder. R2's condition excludes that case.
- **Stalled:** all three changes are listed at `gate`, each with its command, and `--json` agrees.
- **Train:** `■ Train: 3` shows landed, put back, then the live change, then `no loop runs it: /sdlc-factory:land 001`. `--json` matches, and a garbled state file leaves the section out.
- **Read-only:** the scratch tree was unchanged across the `status` runs.

The three named skill tests passed (47 cases). The suite's result for this round is `build/round-2.gate.md`: PASS, with round scope.

**Kept changes.** The rework made both:

- **Landing step for a Ready change:** `SKILL.md`'s Step 1 and Step 3 now exempt a landing under pick 2 from the in-flight rule, and `factory.md` says "though it was touched a moment ago". The checks section *The order of picks* requires that wording.
- **AGENTS.md check:** *The docs* now joins and squeezes the file before matching.

**`checks.md`.** I read each section against the files and ran none. I expect all seven to exit 0.

| Section | Expected | Why |
|---|---|---|
| The report's layout | pass | Step 3 has the three part names in order, the rule between them, "Each leads with the exact command" and the board-columns sentence. |
| The order of picks | pass | Picks 1 to 9 are in order, and the new exemption wording is in Step 1, Step 3 and `factory.md`. |
| A patch round is a wait | pass | Both sentences are in `SKILL.md`. |
| The side file | pass | The condition sits about 40 characters before `factory.md`, within the 60 allowed, and the required phrases are in the side file. |
| Still one call | pass | There is one `status` call, the `Bash(...)` rules look unchanged, and I saw no `factory.py` in either skill file. |
| One layout | pass | The rework didn't touch the orientation prompt, and last round's reading of it still applies. |
| The docs | pass | The REFERENCE and AGENTS strings are in the diff, and both old phrases are removed from `README.md` and `docs/FEATURES.md`. |

**Not run.** The three `/sdlc:status` sessions in the spec's Verification need a model session, so they remain the person's. I checked the skill's report step by reading it only.

## Evidence

```
$ bash /tmp/b524.Zveybd/e2e.sh
$ uv run --group dev pytest -q -n 2 tests/test_skills.py::test_a_skill_s_side_files_are_named_by_it_and_hold_no_gate tests/test_skills.py::test_skills_run_the_script_through_uv tests/test_skills.py::test_status_reads_next_up_s_two_groups
```
