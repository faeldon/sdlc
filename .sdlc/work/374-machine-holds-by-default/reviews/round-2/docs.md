VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:315: "keeps a hold … so the hand gate's hold counts" says "hold" twice over; "so its slots count on the board's machine strip" is plainer {docs S low}

**Kept changes:** all five docs changes from round 1 were made.

| Where | What changed |
|---|---|
| `docs/REFERENCE.md`, `cause unknown` list | The hand gate is no longer given as a step with no cause. |
| `docs/REFERENCE.md`, board strip | The holds now include a hand gate's, and the "holds slots without a hold" parenthesis is gone. |
| `docs/REFERENCE.md` and factory README, hand-built `check` | The "unless it had to wait" clause is gone from both, which matches `_append_wait()`. |
| Factory README, wait rows | A row is added only when the change folder has `runs/`. |
| Factory README, waiting on cores | It now says who holds the slot under per-command holds. |

The kept code and test changes are in too. `hook_settings()` now quotes the path with `shlex.quote()`, and the builder's report says the test runs the hook through `sh -c` and covers the cap. I didn't read the test diff or run it.

**Done well**
- The rework fixed only the false clauses and left the text around them alone.
- The new sentences match the code: the hand gate's hold and ticket cause (`_take_hold()`, `_note_cause()`), and the `runs/` guard.

**What I read**
- `git status` and `git diff --stat`.
- The diffs of `AGENTS.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md`, `docs/REFERENCE.md`, the factory README, the build skill, `factory.py` and `sdlc.py`.
- The round 2 build report and my round 1 review.
- A `grep` over `AGENTS.md`, `README.md`, `docs/`, the factory README and the skills for wording this change could have made false.

I didn't re-read the named docs end to end this round, and I ran no tests or gate.
