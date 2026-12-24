VERDICT: PASS

## Notes

The rework doesn't make any of the four named docs false, and the prompt named no stale line.

The kept code change was made, so I don't raise it again. `_run_in()` now counts a row of commands inside a longer call as told only when the call tells the exit of each one. A last command known to be red stays red. The `evidence.py` docstring, under *A part's exit*, says the same.

No named doc states how a row of commands takes its exit. The factory README says a call that holds the cited commands matches, and points to the docstring for "whose exit a chain tells". Both still hold.

**Done well:** the new rule is written once, in the module docstring, where the factory README already sends a reader, so no other doc needed an edit.

**Read:**
- `spec.md`, the ledger in `decisions.md`, my round 1 review and `build/round-2.md`.
- The diff of `docs/REFERENCE.md`, the factory README, the agent prompts, `mend.md`, the build skill and `factory.py`.
- The `evidence.py` docstring, and the code around `_part_exit()`, `_rows()`, `_run_in()` and `_expected_run()`.
- AGENTS.md, README.md, CONTRIBUTING.md and REFERENCE.md: searched for the row and exit wording, not read through again.

**Commands:** `git status`, `git diff`, `git grep`, `grep`, `sed -n`, `cat` and `ls`. I ran no tests and no gate. I didn't reread `intent.md` or `plan.md` this round.
