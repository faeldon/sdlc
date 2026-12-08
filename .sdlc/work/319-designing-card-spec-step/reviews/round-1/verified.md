- KEPT: code: C1: scripts/board.py:670: a running `--revise` reads `waiting on you: spec draft`, because the resumed session appends no id and its id already has a cost row; test case 022 uses a second id the factory never writes
- KEPT: code: C2: scripts/board.py:586: an upgraded run with a spec-writer session now gets the one-step `spec` track, which replaces the paused build track and round recorded in `runs/step.md` (112 R13)
- KEPT: behaviour: C3: scripts/factory_records.py:503: the same revision defect as C1; the card must read running during a revision, and the test must use the records a resumed session leaves
- KEPT: ux: C4: scripts/board.py:995: a card whose factory spec draft is running or waiting still says `next: /sdlc:spec`, which sends the person to draft a second spec by hand

## Notes

**What I ran:** only reads: `git status`, `git diff`, `grep` and `sed` over `board.py`, `factory_records.py`, `sdlc.py`, `factory.py`, the spec skill, the tests and the round's reviews. I ran no tests and not the gate; `build/round-1.gate.md` is PASS, and the tail I read shows no test count.

**C1 and C3:** these are one fix.
- `cmd_agent()` confirms that a resumed session appends nothing to `runs/spec-writer.sessions`. The plan's test list also requires that a revision over an old draft reads running.
- The `decisions.md` mtime approach does not cover `--recheck`. That limit stays with D1.
- With that approach, a revision that fails without rewriting the draft would read running until `AGENT_TIMEOUT`.

**C2:** the suggested guard, returning None whenever `runs/step.md` exists, assumes a first draft never has that file. I saw it written by `verdicts --record` and by a mend or reask, but did not trace every path a Tier 2 at `plan` can take before its first draft. A test of a first draft started from `/sdlc-factory:build` would settle it.

**C4:** the `next:` line predates this change, but the new track makes the card contradict itself. `/sdlc-factory:build` also drafts a Tier 2's spec at `plan`, so the new wording shouldn't assume the session is `/sdlc-factory:spec`.
