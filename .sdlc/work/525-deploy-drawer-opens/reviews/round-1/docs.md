VERDICT: PASS

## Notes

No doc needs a change. The diff makes `paintDeploy()` write to `d-yours` and clear `d-row`, which restores the deploy drawer that `docs/REFERENCE.md:210-214` already describes. It also removes an `xfail` mark and adds two tests. It adds no command, key, path or convention that a reader would need documented.

No nits.

**Done well:** `test_every_id_the_script_looks_up_is_in_the_markup` has a docstring that states the rule it enforces, so a future id rename can be understood from the test itself.

**What I read:** `git status`, `git diff`, `intent.md` and `decisions.md` (a Tier 1 change, so there is no `spec.md` or `plan.md`). I searched `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for the drawer, deploy cards, the element ids, `test_board` and `xfail`, and read `docs/REFERENCE.md:206-219`; I did not read the four docs in full. I also searched `scripts/board.html` for `d-row`, `d-yours` and `d-head`. I ran no tests and not the gate.
