VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:3025: the edited line is now longer than its neighbours, so the paragraph could be re-wrapped. {docs S low}
- Done well:
  - The README's autopilot paragraph now matches the new order: `accept` runs after `--begin`, a failing change is ejected on its own, and a refused eject ends the train with `train --stop`.
  - The `cmd_accept` and `accept_due` docstrings name 635 and every reader of the rule.
  - The `By: autopilot` description in REFERENCE.md is updated to "after its train begins".
- I found no other doc that still says autopilot runs its checks before the train. I searched README.md, docs, AGENTS.md, the factory README and skills, and `.sdlc/*.md`.
- Docs and files read:
  - The diff for `docs/REFERENCE.md`, `plugins/factory/README.md`, `factory.py` and `landing.py`.
  - The land skill and `resume.md`.
  - `intent.md`, only its opening part.
- I did not read `spec.md` or `plan.md`, and I read the code diffs only as far as the docs they back.
- Unsure: `plugins/factory/README.md:220` says autopilot's train ejects a change whose gate goes red. That is a different fault from the checks one, so I judged it still true.
