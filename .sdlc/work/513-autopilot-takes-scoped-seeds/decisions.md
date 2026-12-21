# Decisions

- [x] D1 (builder round 1, default): (open question 3) A priority only sets the order and is passed to the planner; nothing in the script acts on `low`. Going ahead with the order alone unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: order alone — one rule, and `low` seeds already come last; a `low` seed may still open while a `high` one waits
  - OPTION: `low` only if there is room — closer to "only if there is room"; a second script rule, plus a requirement and a test
  - WHY: the spec's Design leaves it to the person and builds the order alone
  - REASON: spec
- [x] D2 (builder round 1, finding): on a host where no factory step has run yet, `.sdlc/reports/` has no `.gitignore`. The ranking file would then show as untracked in the main checkout until `--begin` removes it. AGENTS.md, the README and the skill say it is "ignored by the `.gitignore` any factory step leaves there", rather than claiming it never dirties a checkout. → decided: seen
- [x] D3 (approver round 1, look): plugins/factory/scripts/autopilot.py: `shown`'s ranking block — The block is uncapped and sits before `Bounds:`. A run naming about 25 or more seeds pushes the seeds/themes, level and guards lines past the dialog's 40-line cut, though Step 1 prints `shown` in full beforehand. The security reviewer's fix is to put `Bounds:` above the ranking block, or have the cut always keep `Bounds:`. The person decides whether to accept it as built, file it, or send it back. → decided: accepted as built
  - RISK: low: the approving dialog could hide the guards line on a very long ranking, and the caps still show.
