VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:823: The board paragraph describes only the round's step track (from `runs/step.md`) and the landing's. It could add that a Tier 2 card under Designing now has a one-step `spec` track: elapsed time alone while the spec-writer runs (up to the 3-hour timeout), then `waiting on you:` once the draft is in. The `board.py` docstring already says this, so it isn't required. {docs S low}
- NIT: scripts/board.py:659: D1's default assumes the `--recheck` gap is "stated in `_spec_progress()`'s docstring", and it isn't. The docstring names a first draft and a revision as running, but doesn't say that a recheck reads `waiting on you: spec draft` while it runs. One sentence there would make D1's assumption true. {docs S med}

**Done well**
- `spec_running()`'s docstring explains why a revision needs a different marker from a first draft, and which file times it uses.
- `_spec_progress()`'s docstring says why a run with `runs/step.md` is left alone (112 R13).
- The board section of `docs/REFERENCE.md` still holds after the rework:
  - Which cards sit under Designing (line 768).
  - Each card's `next:` line names its own tool's command (line 780), including the new spec lines naming `/sdlc-factory:spec NNN`.
  - The seed card's running and waiting states (lines 874–878), which now cover a revision too.

**What I read**
- `intent.md` and `decisions.md`.
- The diff of `scripts/board.py`, `scripts/factory_records.py` and `tests/test_board.py`.
- The board section of `docs/REFERENCE.md` (lines 715–894).
- Greps over `README.md`, `docs/`, `plugins/factory/README.md` and `AGENTS.md` for the spec records and board terms.

`AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md` have nothing this rework makes false. I ran no tests or gate.
