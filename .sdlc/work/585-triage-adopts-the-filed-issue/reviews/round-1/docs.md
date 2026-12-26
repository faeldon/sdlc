VERDICT: PASS

The docs match the diff. I found no false statements and no gaps worth a CHANGE.

## Notes
- NIT: docs/REFERENCE.md:~1385: the `mark-triaged` sentence runs about 140 characters past the wrapped lines around it. Rewrap it. {docs S low}
- NIT: docs/REFERENCE.md:~1370: the `new --seed` sentence wraps unevenly. {docs S low}
- NIT: skills/triage/SKILL.md:~230: the `mark-triaged` sentence runs on past the wrap. {docs S low}
- Done well:
  - REFERENCE.md says each new fact once, in *Issues people file* and the register table.
  - CONTRIBUTING.md documents the tracker interface changes: `issue()`, `mark(label=False)`, `keep_from` and `seed_body`.
  - The triage and intent skills, and the factory README's `closes:` line, now agree on `filed`.
  - The factory README's `closes:` and `issue`-signal wording matches the code. `sdlc.py` sets `filed`, and `landing.py` reads it as the `issue` signal.
- I read the diffs of the docs, the skills and the factory README, plus the `sdlc.py`, `landing.py` and `trackers/github.py` hunks. I also read `intent.md` and grepped `README.md`. I did not read `AGENTS.md` beyond its prompt context. I ran no commands beyond `git` and `grep`.
