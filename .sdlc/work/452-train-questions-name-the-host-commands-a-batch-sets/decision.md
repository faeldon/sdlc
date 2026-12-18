DECISION: READY

**Why:** The round 2 reviewers (code, test, docs, behaviour, security) all return `VERDICT: PASS`. The round 2 gate is green, and R1–R14 each have a test or a `checks.md` section that would fail without the change. The one rework was D2, which makes `release.remote` the seventh close key. The person decided D2 in `decisions.md` (`→ decided: the assumed default, confirmed`), and the build follows it.

**Open items**
- None. No CHANGE item is open.
- The security reviewer's Medium nit on `plugins/factory/scripts/landing.py:956` is still open. `_close_value()` lets U+202E and U+2028 through raw into the landing's question text. It changes only how a value is displayed, and nothing a later run would stop on. `notes.md` doesn't exist, so the nit isn't written down there. Landing it as is leaves it unrecorded, so it would be worth filing by hand: `plugins/factory/scripts/landing.py: _close_value() — escape Unicode categories Cf, Zl and Zp {robustness S med}`.
- The docs reviewer's nit on the *Needs you* sentence in `docs/REFERENCE.md` is also open. That sentence is R13, which the spec asks for, so no action is needed.

**Decisions to confirm**
- No blocking decision is unticked, and no default is open.
- D1 was settled by the approver, and D2 and D3 were decided by the person.
- D3 records that `spec.md` still says "six" close keys while the code and docs now say seven. The person read it and said okay.

**For the person at ship**
- Look first at `plugins/factory/scripts/landing.py`: `CLOSE_KEYS`, `close_keys_set()`, `_close_value()`, `base_cleanup()`, `land_signals()` and `land_question()`. Then look at `plugins/factory/scripts/autopilot.py`: `land_batch()` and `preview_question()`. Both files are on `[review] sensitive`.
- `scripts/closing.py` and `scripts/sdlc.py` are untouched. The change shows and holds more, and moves nothing that runs.
- The spec's Verification asks the person to run these steps on a scratch host:
  - Run `/sdlc-factory:land`. The base should set `land_deploy`, `close_cleanup` and `close_cleanup_runs`, and a ready change should set `git.push`. Check the dialog shows the deploy, cleanup and `what its changes set…` clauses and the `What a close runs, as it sets it:` lines. Then answer `no`.
  - Run `/sdlc-factory:autopilot --preview`. Check the question names the cleanup after the deploy.
- Published interfaces:
  - The landing's and autopilot's WAIT questions gain clauses, and no new answer is added. The spec's *Contracts touched* names this.
  - The seventh key, `release.remote`, rests on D2, where the person approved it.
- **IMPACT**
  - IMPACT: minor — a landing's question and autopilot's preview now name each cleanup and what a change sets for a close. A change that sets a close key now needs the person's yes, and autopilot holds it for them.

**Each undone item's disposition**
- `notes.md` has no unticked items, so no `- UNDONE:` lines apply.
