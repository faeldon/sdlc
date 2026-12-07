VERDICT: CHANGES

- CHANGE: [correctness] scripts/sdlc.py:10746: the new comment says `/sdlc:update` handles the restart-only case "through `update --installed`'s `restart_first`", which is false. `skills/update/SKILL.md` runs plain `sdlc.py update`, and `update_report()` sets the `restart_first` it reads. `update --installed` (`installed_check()`) is the one `/sdlc:setup` runs. Say "through `update`'s `restart_first`".
- CHANGE: [correctness] plugins/factory/skills/build/SKILL.md:425: the Outcome asks for `run_in_background` on `gate` and every other script step that can take minutes, but `open-seed` is still a bare foreground command. It runs the host's `commands.worktree_setup`, which `factory.py` allows up to 15 minutes (`SETUP_TIMEOUT`), so a slow setup blocks the person just as the gate did. Add the same sentence after its block: run it with `run_in_background` and read its JSON when it exits, before carrying on.

## Notes

- NIT: plugins/factory/skills/land/SKILL.md:108: the two inserted background sentences were not rewrapped, leaving new lines of about 120 columns here and at line 178, in a change that pays down long lines; rewrap both paragraphs {style S med}

Done well:
- The `# fmt: skip` pass changes formatting only. The ASTs of `tests/test_train.py` and `tests/test_autopilot.py` match `HEAD`, with three pragmas left in each, and `notes.md` says why each was kept.
- `scripts/sdlc.py` has the same AST as `HEAD`, and `scripts/indicators.py` differs only in the `_names()` docstring.
- The rewrapped hunks I read in the docs and agents show no change of wording.

What I ran:
- `uv run --group dev pytest -q tests/test_skills.py`: 513 passed.
- An AST comparison of the four Python files against `HEAD`.
- `grep` and `awk` checks on the skills and on line lengths.

The gate record for round 1 is PASS. I did not rerun the gate.
