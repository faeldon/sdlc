VERDICT: PASS

## Notes

**What I ran.** The end-to-end path is `sdlc.py status` from this worktree, run in a scratch repo with its own `HOME`. It had three factory changes at `build`, each with no `runs/owed.md`, and a hand-written train state.

- **Factory line:** with the factory enabled, `■ Factory: enabled` is the second line. With no settings, the line is absent.
- **Disabled:** that run prints "factory" three times, all in the `/sdlc-factory:build NNN` commands of changes that have a `runs/` folder. R2's condition excludes that case.
- **Stalled:** all three changes are listed under `■ Stalled` at `gate`, each with its command. `--json` gives the same step and round.
- **Train:** `■ Train: 3` follows `■ Landing`, in the train's order: landed, put back, then the live change. The last line is `no loop runs it: /sdlc-factory:land 001`, and `--json`'s `train` matches.
- **Garbled train state:** the Train section is left out.
- **Read-only:** file names, times and sizes in the scratch repo and its git directory were unchanged across the two enabled `status` runs.

The named status and stall tests I ran passed (22). The suite's result for this round is `build/round-1.gate.md`: PASS, with round scope.

**`checks.md`.** I read each section against the files and ran none of them. I expect all seven to exit 0.

| Section | Expected | Why |
|---|---|---|
| The report's layout | pass | Step 3 has the three part names in order, the rule between them, "Each leads with the exact command" and the board-columns sentence. |
| The order of picks | pass | Picks 1 to 9 are there in order, with "Take every pick that applies" and pick 3's Needs you and Stalled wording. |
| A patch round is a wait | pass | Both sentences are in `SKILL.md`. |
| The side file | pass | The condition sits about 40 characters before `factory.md`, within the 60 allowed. All the required phrases are in the side file. |
| Still one call | pass | There is one `status` call, the `Bash(...)` rules look unchanged, and neither skill file names `factory.py` as far as I read them. |
| One layout | pass | The update section names the report, both skill files and `sdlc-path`, with none of the banned words. `hooks.json` has no diff. |
| The docs | pass | The REFERENCE and AGENTS strings are present, and neither old phrase is in `README.md` or `docs/FEATURES.md`. |

**Not run.** The three `/sdlc:status` sessions in the spec's Verification need a model session, so they remain the person's. I checked the skill's report step by reading it only.

## Evidence

```
$ bash /tmp/b524.Zveybd/e2e.sh
$ uv run --group dev pytest -q tests/test_status.py tests/test_stalled.py -k 'train or no_owed or no_record or factory or plugin'
```
