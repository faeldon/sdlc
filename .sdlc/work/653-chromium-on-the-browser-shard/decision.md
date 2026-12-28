DECISION: READY

**Why:** Round 2 is all `VERDICT: PASS`. Round 1's one kept change, that the fixture's fail-or-skip wasn't tested through the fixture itself, was fixed. The builder broke the fixture on purpose and both new cases went red. The full gate exited 0. What's left is nits, none of which a later run would stop on. The mirror copy of `gate.yml` and the by-hand `./check.sh --remote` run are person steps at the landing. Neither stands in for a test the repo could run, since the pin, the shell guard, the `required` env and the fixture's fail-or-skip are all tested.

**Open items:** None. F1, F3, F5 and F6 are minor nits that were weighed and not filed. They are not `notes.md` items.

**Decisions to confirm:**
- SETTLED: D1: The intent's Approach leaves out `check.yml`. A missing `required` setting there only means a browser test skips quietly in CI, which is how it behaves today. A failed install there already fails its own step, and CONTRIBUTING.md's wording stays true.
- SETTLED: D2: The Approach asks for no starting weight. `split()` knows only test seconds, so the 20 s weight is a guessed constant. The intent said to add it only if it was one line, and the builder left it out.

**What the person should see at the landing:**
- SHOWN: Until the mirror's `main` holds this `gate.yml`, `check_workflow()` sees the copies differ and every remote gate falls back to local. That includes this change's own gates and those of every open worktree still holding the old file.
- SHOWN: `check.yml`'s Linux job does not set `SDLC_BROWSER=required`, so a missing browser there still skips (D1, findings F4 and F6).

**A check only the person runs:**
- PERSON: After landing, copy this `gate.yml` to the gate mirror's `main` (CONTRIBUTING.md, *The round gate off this machine*). Then run `./check.sh --remote` from the base branch, and confirm the remote gate runs with the pin and the Chromium install only on shard 1. The maintainer does both.

**For the person at ship:** Look first at `tests/remote_gate.py` (`split()` and `shard_command()`), then the shell-guarded `playwright install` step in `.github/workflows/gate.yml`, then the `chromium` fixture in `tests/test_board_browser.py`. Both sensitive paths are touched: `.github/workflows/gate.yml` and `tests/remote_gate.py`. No published interface changes, and nothing here ships to a host.

- IMPACT: none — this is the repo's own remote gate and its harness, and nothing a host or a holder of the previous release receives changed.
