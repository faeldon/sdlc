VERDICT: PASS

I found no doc that is now false, and nothing the diff adds that a reader needs and can't find.

## Notes
- The field names in `docs/REFERENCE.md` and `skills/retro/SKILL.md` match `scripts/retro.py`: `horizon_days` (28, from `ESCAPE_HORIZON_DAYS`), `shown`, `not_yet`, `by_close`, `older`, `unplaced` and `named`.
- The docs say a finding `names` a bug when its text cites it, and that `on_paths` only means it shares a file. They say the same in REFERENCE.md and in the skill, including the step that reads which layer should have caught an escape.
- I checked only the field names against `retro.py`, not the logic behind them. I read the diff of `docs/REFERENCE.md` and `skills/retro/SKILL.md`, and the `retro.py` lines above. I didn't read the test diffs, `AGENTS.md`, `README.md` or `docs/CONTRIBUTING.md` in full. I also read the round-1 `docs.md`, which also passed.
- NIT: docs:`docs/REFERENCE.md`:1502–1527 {docs S low}: the `bugs` paragraph now packs many figures into one block, and a short list would read more easily.
- Done well: both docs warn that `on_paths` is never evidence the review saw the bug.
