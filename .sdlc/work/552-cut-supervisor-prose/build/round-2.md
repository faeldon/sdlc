# Build report: 552, rework of round 1

All three kept changes and the nit are in, and everything is still uncommitted. The build skill's eight files are now 58,167 bytes (ceiling 62,500), and its `SKILL.md` is 31,466 (ceiling 31,500). The new sizes are in `plan.md` and the test comments.

## Kept changes

- **C1 (code), `seed.md` S4:** the step is back: "then the run, as Step 1 shows it for a change". `start` gives a seed's `preview` already cut, so there are no uncut run lines to print from it. When the preview ends in "… more lines", the skill now says to show `details` whole and each role's model from `models_at`. The models needed naming because `details` doesn't list them.
- **C2 (test), `checks.md`:** *Orienting keeps its reads and its pointer* now joins the lines and squeezes the spaces before it greps. I ran its block on three versions of `orienting.md`:
  - as built, it passes;
  - with every word on its own line, it passes;
  - with `factory.py sweep` removed, it fails and names it.
- **C3 (docs), factory README:** the line now says the build shows what moved and the undo, or, for a run it holds, how far behind the base it is. I searched the docs and the plugin for "how far behind", and nothing else describes that count.

## Nit

- **`SKILL.md` Step 1:** it now shows what `preview` leaves out: the run's `mode`, and `ui`'s `serve` and `paths` when set. This also covers what D2, the behaviour reviewer's finding, describes. I left D2's line in `decisions.md` alone, since answering it is the person's.

## Tests

- 907 tests pass across the seven test files that read what this round touched, the three new tests among them. Ruff passes, and so do all five acceptance checks.
- I added no suite test. C1, C3 and the nit are wording changes that no test in the suite would catch if they were undone.
- I haven't rerun the whole suite since round 1's single full run, so the gate will be the first full pass on this tree.

There is no `notes.md`; nothing was left over. No new decisions this round, and D1 still stands as built.

## For the person

- PERSON: start a second session with `claude --plugin-dir` on this worktree and run `/sdlc-factory:build` on a small change up to its question, then answer `no`, the maintainer
- PERSON: after a context summary in that session, check that the shorter `orienting.md` is printed whole and the next update has the three parts of `/sdlc:status`'s layout, the maintainer

## Evidence

```
$ uv run --group dev pytest -q tests/test_skills.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_holding.py tests/test_surface.py tests/test_feature_map.py tests/test_nothing_local.py
$ uv run --group dev python /tmp/552-rewrap.py
$ uv run --quiet --script scripts/sdlc.py accept 552
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
```
