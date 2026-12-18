DECISION: ESCALATE

**Why:** All 14 requirements have code, and the round 1 reviewers (code, test, security, behaviour, docs) all say PASS. The gate is green, and R1–R14 have tests or `checks.md` sections that would fail without the change. D2 is still open. It asks whether `release.remote` counts as a close key. That is scope, and the build follows the spec's six keys, not the seven D2's default assumes. Only the person can decide it, so the decision is ESCALATE.

**Open items**
- None are CHANGE items. Round 1 is all PASS.
- The security reviewer's Medium finding is not fixed. `_close_value()` leaves U+202E and U+2028 raw in the landing's question text. It is carried as a nit below.

**Decisions to confirm**
- SETTLED: D1: The spec's R6 and Design say `commands: []` and write the clause's condition as `any(c.get("commands"))`. The build follows that, the `commands` signal still shows for an unparsable config (R3), and the batch is never clear.
- ESCALATED: D2: Close's push goes to `release.remote`, read from the main checkout as close starts. A change could therefore move where later closes push, and no question would name it. Adding the key departs from the spec's six-key list and its README wording, and it changes which settings the landing's yes covers. The person must choose between these:
  - OPTION: add `release.remote` to `CLOSE_KEYS` — one tuple, already pinned by R5's test against `CONFIG_KEYS`. The spec and README key lists grow by one.
  - OPTION: keep the spec's six keys — no spec drift. A change can still move a close's push target to a remote git already has, with nothing shown.
  - WHY: it is the same kind of gap as `git.push`, and the fix is one line.

**Every other reason you escalate for**
- None beyond D2.

**For the person at ship**
- Look first at `plugins/factory/scripts/landing.py`: `close_keys_set()`, `_close_value()`, `base_cleanup()`, `land_signals()` and `land_question()`. Then look at `plugins/factory/scripts/autopilot.py`: `land_batch()` and `preview_question()`.
- Both files are on `[review] sensitive`.
- `scripts/closing.py` and `scripts/sdlc.py` are untouched, so 448 R3 still holds. The change shows more and holds more, and it moves nothing that runs.
- No published interface is changed beyond what the spec's *Contracts touched* names. The landing's and autopilot's WAIT questions gain clauses, and no new answer is added.
- The spec's Verification names these steps for the person, and the prompt asks me to judge the rest as if they are done there:
  - Run `/sdlc-factory:land` on a scratch host. The base sets `land_deploy`, `close_cleanup` and `close_cleanup_runs = true`. A ready change sets `git.push = ["close"]`.
  - Check the dialog shows the deploy, cleanup and `what its changes set…` clauses, and the `What a close runs, as it sets it:` lines. Then answer `no`.
  - Run `/sdlc-factory:autopilot --preview` on the same host. Check the question names the cleanup after the deploy.
- None of these stands in for a test the repo could run. The new tests cover the same strings, `land-check` entries and clauses.

- IMPACT: minor — a landing's question and autopilot's preview now name each cleanup and what a change sets for a close. Autopilot also newly holds such a change for the person.

**Each undone item's disposition**
- `notes.md` has no unticked items, so none are listed.
- Two nits were raised in the reviews. Neither is in `notes.md`.
  - The security reviewer's nit on `landing.py:956`. It is a bounded fix on a named path, so it is filed as a nit rather than a seed. The mend has it on `_close_value()`: escaping categories `Cf`, `Zl` and `Zp` would stop a rendered value from looking different from what runs.
  - The docs reviewer's nit on the *Needs you* sentence. That sentence is R13, which the spec asks for, so no action is needed.
