VERDICT: PASS

## Notes
- The round 1 nit is resolved. The `--retire`/`--retag` sentence in `docs/REFERENCE.md` is now a short paragraph of its own, after the retire rules.

What is done well:
- `README.md`, `docs/FEATURES.md` and `docs/REFERENCE.md` agree with both skills' `SKILL.md` on each point I compared:
  - `--retire` takes only its own kind's reasons.
  - `--retag` is on `/sdlc:bug` only.
  - A nit is never retagged.
  - Only a new bug's severity is asked for.
  - A bare id still asks.
- The skills' argument hints and descriptions name the flags, and `tests/test_skills.py` pins the wording.
- Nothing in `AGENTS.md` or `docs/CONTRIBUTING.md` names the argument forms, so neither needed a change.

I read `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` (grep for "retire" only), `docs/REFERENCE.md`, `docs/FEATURES.md`, both `SKILL.md` diffs, `tests/test_skills.py`, and `intent.md`. I ran `git diff` and grep only, no gate or tests.
