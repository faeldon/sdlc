VERDICT: PASS

Every place the intent names now points a factory change at `/sdlc-factory:land` first. `/sdlc:ship` appears only for a change land refuses. A repo-wide grep for the old wording ("ready to ship", "ready for the person to ship", "order to ship them") finds none outside tests and the change's own folder. The gate record (`build/round-1.gate.md`) is PASS. I ran no tests myself.

## Notes
- NIT: `tests/test_skills.py:2646`: the README bullet is cut with `.split(" - **")[0]`. That is brittle if the bullet's wording changes, though it fails loudly rather than passing by accident. {tests S low}
- NIT: `plugins/factory/skills/decide/SKILL.md` has another `/sdlc:ship NNN` pointer, in the `ship`-next line near line 155 ("for a READY change, `/sdlc:ship NNN` from its worktree"). It is accurate for hand rework, so I left it as a nit and not a finding. {docs S low}
- Done well:
  - Requirement coverage: all five places named in the intent are reworded.
  - Extra places: `status/SKILL.md`, `land`'s own description and the ASCII flow in the factory README are fixed too.
  - The test: it folds whitespace before matching, so a phrase broken across lines is still caught, and it checks the land-before-ship order in the build description and the README bullet.
  - Constraint: `ready`'s command name and output are unchanged, only its help text and docstring.
- Tests and commands run: read the gate record, then grepped the repo for the old wording. I ran no named test.
