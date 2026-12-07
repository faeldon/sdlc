DECISION: READY

**Why:** Round 1 passed on all five reviews (code, test, docs, security and behaviour). The gate's first attempt failed on 3 tests, one of them a config-equality test that lacked `behind: 20`. Attempt 2 was green, covering ruff, format, pytest and `claude plugin validate --strict`. Reviewers matched each of R1–R16 to code and a test or check, and nothing suggests the spec was wrong. What is left is a few nits. The one that matters is the symlink hardening in `_replay()`, which the security reviewer rated Low. It was recorded as F2, so `findings.md` carries it. No Critical or High finding is open.

**Open items:**
- security: `_conflict_stages()` drops the mode field, so `_replay()` could write through a symlink at a conflicted path (F2, Low, recorded). It needs a change that adds a symlink at a path that conflicts, and the resolver could already write that content.
- code: `_replay()` uses bare `subprocess.run` where the rest of `landing.py` uses `factory._git` (F1, nit).
- docs and test: three lines run past the wrap width (F3–F5, nits).

**Decisions to confirm:** The change folder has no `decisions.md`, so there are no blocking decisions or open defaults.

**For the person at ship:**
- Look first at `landing.py`: `cmd_resolve()` (conflict stages and the kept record), `_replay()`, `_train_eject()` and `_train_stop()`. A replayed resolution writes bytes into a worktree, so these decide what content goes in.
- Then look at `_train_begin()`, `_train_fix()` and `_fix_of()` for the per-change `--fix` and the old-state shim.
- Published interfaces:
  - `templates/checks.md` and the builder brief copy of it. The spec's R13 approves the edit. `.sdlc/setup.json` is re-recorded.
  - The `[land] behind` key. It is in the spec's R1, R2 and R16, and it is read from the base branch.
  - `train --begin`'s output changes from `fix` to `fixes`. R11 covers it.
- Reviewers read the `checks.md` sections for R12, R13, R14 and R16 but did not run them. `sdlc.py accept` will run them at ship.
- The spec's Verification asks the person for two paid runs: a real two-fix batch, and a gate ejection followed by a replay with no resolver session.

- IMPACT: minor — a host can newly set `[land] behind`, repeat `--fix` once per change, and get a gate-ejected change's conflict resolution replayed on its next stack. `train --begin`'s output key `fix` becomes `fixes`.

**Each undone item's disposition:** `notes.md` doesn't exist, so there are no unticked items.

**How to recover:**
- `- RECOVER: templates/checks.md: git revert the change's commit. The builder brief copy and `.sdlc/setup.json` revert with it, so `drift` stays clean. Fix forward: a host that copied the template into `.sdlc/templates/` keeps its own text, so reword that copy by hand.`
