VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:1704: "`changes`, each change's own figures, is printed only with `--metrics`" now comes right after `causes`' own `changes` key, which is always printed. Writing `cost.changes` would keep the two apart. {docs S low}

The nit above is still true and is repeated word for word. The sentence now starts on line 1703. The other round 1 nit, about `rounds` and a share sent back by no round, is fixed in both the code and the doc.

**Done well**
- The reworked `docs/REFERENCE.md` sentences match `_rework_causes()`:
  - `usd` keeps six places. The part is rounded to four, so the causes add up to it at that precision.
  - `rounds` skips a share that no round sent back.
- The `_rework_causes()` docstring says the same two things as the reference.
- The rework changed no command, config key or record field, so `AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md` need no edit.

**Read**
- Docs: `AGENTS.md` (from the session context) and `docs/REFERENCE.md` (the reworked Cost paragraph, checked against the diff). I didn't reread `README.md` or `docs/CONTRIBUTING.md`, which passed in round 1 and which the rework didn't make false.
- Change records: `intent.md`, `spec.md`, `plan.md`, `decisions.md`, `reviews/round-1/docs.md` and `build/round-2.md`.
- Commands: `git status`, `git diff` (without `tests/` and `.sdlc/`), and `grep` over `docs/REFERENCE.md` and `scripts/retro.py`. I didn't run the tests or the gate.
