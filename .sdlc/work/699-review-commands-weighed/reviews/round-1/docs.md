VERDICT: PASS

The diff changes four overlap markers in `docs/FEATURES.md` from `unevaluated` to `keep`. They are `command:code-review` on `/sdlc:ship`, `command:code-review` on `/sdlc-factory:build`, `command:simplify` on `cost`, and `command:security-review` on `ship-security`. Every doc I read stays true.

- `docs/REFERENCE.md` (lines 3361–3366) defines the marker states as `unevaluated`, `keep` and `wrap`, so `keep` is valid. It also says the `propose` lines cover only `unevaluated` overlaps, so the four evaluated ones now drop out of the proposals. That matches what the change intends.
- The `command:ship` and `command:steward` markers are unchanged, as the intent says.
- No doc quotes the changed markers, so nothing else goes stale.
- The change adds no command, key or convention that needs a new doc line.

## Notes
- Done well: the diff is limited to the four markers. It leaves `skills/ship/` and the factory's prompts alone, as the intent requires.
- Read `intent.md`, the diff, `docs/FEATURES.md`, and the `README.md`, `AGENTS.md` and `docs/REFERENCE.md` passages that mention `FEATURES.md` or the overlap states.
- I did not read `evaluation.md`, so I haven't checked it against the markers. The folder is untracked in the worktree, and judging the verdicts is outside a docs review.
