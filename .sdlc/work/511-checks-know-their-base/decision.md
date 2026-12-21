DECISION: READY

**Why:** Every requirement R1–R12 is built and tested, and the builder broke each one to watch its test fail. Round 1's reviewers all passed except the test reviewer. Its one CHANGES item, a fragile grep in `checks.md`, was dropped by the arbiter after the arbiter ran the combined block and it exited 0. Only nits remain, and the findings file already records them as minor. I found no Critical or High finding, no disagreement and no departure from the spec. The one deviation, where the landing shows the warning, is recorded in `plan.md`.

**Open items**
- None. Test reviewer's C1 (`checks.md` multi-word greps) was dropped by the arbiter in `verified.md` with a stated reason.

**Decisions to confirm**
- None. The change folder has no `decisions.md`, so no blocking decision or open default is waiting.

**What the person should see at the landing**
- SHOWN: `plugins/factory/scripts/landing.py` is a `[review] sensitive` path, and this change edits it (R7). It adds a `warning` per check and one `checks` signal line, never an exclusion — the landing question should show it as a touched sensitive path.
- SHOWN: The warning shows in `land_shown()`'s `Acceptance checks` list, not in the question's `details` text as the spec says, because `details` lists no commands. `plan.md` records this — a small departure the spec's own wording led to.
- SHOWN: Ship's `SKILL.md` Step 1 was squeezed onto one long line to stay under its line budget. Findings F1 and F4 call it unwrapped, and the README edit in F5 is ragged. These are cosmetic, and each is filed as minor.

**For the person at ship**
- Look first at `scripts/sdlc.py`: `cmd_accept()` (`SDLC_BASE` set or removed for every check, and the `--base` ancestor refusal) and `acceptance()` (`warnings`).
- Then `plugins/factory/scripts/factory.py`: `accept_base()` and `_accept_attempt()`.
- Then `plugins/factory/scripts/landing.py`: `land_parts()`, `land_signals()` and `warnings_by_check()`. F2 notes that `warnings_by_check()` matches a warning to its check by name prefix. It is safe today because it matches longest name first.
- No published interface needs the person's earlier approval. The spec's *Contracts touched* names the `checks.md` contract in REFERENCE.md, and it stays true. `accept` is not pre-approved, the read-only list is unchanged, and `templates/checks.md` is untouched.

- IMPACT: minor — a `checks.md` check can now read `"$SDLC_BASE"`, and `accept` takes `--base`. Existing checks run and are judged as before.

**Undone items:** `notes.md` doesn't exist, so there are no unticked `- [ ]` items to dispose of.
