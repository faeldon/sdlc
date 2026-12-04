VERDICT: PASS

The landing round is clean. The only conflict, in land's `description:` line, is resolved with no markers left. 275's "shipped with the impact its approver proposed…" clause is kept, and 281's one-word "ready to land" edit sits on top of it.

The reworded places now name `/sdlc-factory:land` as the hand-off, with `/sdlc:ship` only for what land refuses. They are the build and land descriptions, `decide`, the status skill, both READMEs and `ready`'s help text and docstring in `factory.py`. The new test `test_no_factory_hand_off_says_ready_to_ship` is in the diff, and `tests/test_skills.py` passes in full. `ready`'s command name and output are unchanged; only its help text changed.

## Notes
- There is no `checks.md` (Tier 1), so there are no acceptance checks to read.
- There is no end-to-end command beyond the skills tests. I did not run the full suite, and the gate record is `build/round-1.gate.md`.

## Evidence
$ uv run --group dev pytest -q tests/test_skills.py
