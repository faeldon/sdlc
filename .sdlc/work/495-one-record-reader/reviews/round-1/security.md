VERDICT: PASS

## Notes

The change adds no new trust boundary, and every security control the factory relies on still behaves the same.

**Trust boundaries looked at (STRIDE)**
- **Where `factory.py` now gets parsing code.** Every factory command now loads `scripts/run_records.py` from beside the `sdlc.py` that `sdlc_path()` names. There are two possible places. One is the clone the factory is read from in place, the same checkout as `factory.py`. The other is the sibling `<cache>/<marketplace>/sdlc/<version>/` in the user's plugin cache, which must report the factory's own version. Landing already ran code from that same `sdlc` (`ship`, `close`), so no new party can supply code (Tampering, Elevation). The builder edits the change's worktree, never the plugin root, which is the same as before for `factory.py` itself.
- **Autopilot's own-code guard.** `SDLC_OWN` includes `scripts/`, so `code_changed()` and `own_paths()` still cover the moved module. A change that edits `run_records.py` still holds autopilot and still ends a run whose own code changes under it.
- **Refusal path (R4).** With no matching `sdlc`, `factory.py` exits 1 with one line on stderr, before it parses any arguments. That also covers the hooks and the `command-run` shell prefix. It fails closed: commands stop rather than run on unchecked records. The message holds only a path and versions, no secrets.
- **Purity.** `run_records.py` imports only the standard library. It has no subprocess, `exec` or `eval`, and nothing is bound into it, so a script loading it gains no new reach.

**Did any verdict-bearing rule change?** I compared each moved name with docstrings dropped and `factory.` / `run_records.` prefixes stripped (`/tmp/rr495/cmp2.py`):
- **Factory side.** Each name `factory.py`, `landing.py`, `run_state.py`, `autopilot.py`, `evidence.py`, `parking.py` or `holding.py` dropped matches its definition in `run_records.py`. That includes `held`, `held_approves`, `read_park` and `landed_tip`.
- **The three that differ only in form, and are equal in value:**
  - `BEFORE_BUILD_ANSWERS` is `("done", "not needed")` either way.
  - `URGENT_AFTER` is `30*60` (it was `GATE_TIMEOUT`, which is `30*60`).
  - `newest_round` now inlines `build_round()`.
  - `RISK_OTHER`, which moved out of autopilot, is still 1, so no risk weight that controls auto-approval changed.
- **Pairs kept apart.** The names that still differ are exactly the nine in `KEPT_APART`, and each is still defined on both sides.
- **Core side.** The renamed module defines the same names as before, none added or removed, and every definition is AST-equal to the old `factory_records.py`. So what `status`, the board, the hand gate, close and retro read is unchanged.
- **Ledger and approval checks stay in the factory.** `vouched()`, `ever_vouched()`, `session_edits()`, `risk_paths()` and `checks_clearance()` were not moved or touched.

**Other checks**
- The `[review] sensitive` list in `.sdlc/config.toml` never named `factory_records.py`, so the rename takes no file out of deep review.
- The gate record `build/round-1.gate.md` shows PASS: `./check.sh --round`, `Scope: round`, exit 0.

**What I ran**: `git status`, `git diff --stat`, `git show HEAD:` copies of each changed script into `/tmp/rr495/`, two AST comparison scripts, and greps of `.sdlc/config.toml`, `autopilot.py`, `factory.py` and `run_records.py`. I did not run the gate.

- NIT: .sdlc/config.toml:37: `held_approves()` and `ledger_line()` now live in `scripts/run_records.py`, and both scripts read through them to decide whether a build question or landing can approve itself. Consider adding the module to `[review] sensitive`, so a change to one rule there gets the deep review on both sides at once {robustness S low}
