DECISION: ESCALATE

**Why:** The build matches the spec, and round 3 is all `VERDICT: PASS` with only nits left. The one thing open is D3. The spec left it to the person whether the new `land-check --asking` write belongs on AGENTS.md's list of writes made before a WAIT. No ledger line records an answer, and this diff touches the sensitive `landing.py`, so I can't carry it with CONFIRM.

**Open items**
- No unresolved CHANGE in round 3.
- Code, test and docs each raised a nit in round 3, filed as minor in `findings.md`: F15 (`cmd_land_check()` joins the blocks itself instead of calling `land_shown()`), F16 (the test helpers `_signalled` and `_note` could be shared with `_ready`), F17 (no new docs point).

**Decisions to confirm**
- SETTLED: D1: This is an implementation detail of how the preview reads `land_shown()`'s output. Spec line 20 names the single lines (`Host's probe`, `Skills' cases`, `Deploy after…`, `Cleanup after…`), and the code reads them by label (`SINGLE_LINE_RE`). Round 1 flagged keeping the label list in step with `land_blocks()` (F2, minor). Rounds 1–3 passed it.
- SETTLED: D2: Spec R8's own check, `test_a_broken_shown_record_is_a_warning_never_a_refusal`, covers a corrupt or wrong-shaped record. Round 3 confirms it now covers records with missing keys and an entry that isn't a dict. An absent file on a first landing is the normal case, and a warning there would be noise on every first question.
- ESCALATED: D3: The spec (line 135) says a person may want the `land-check --asking` write listed with the eight writes made before a WAIT, and no ledger line answers it. That is the person's policy call about what the map of pre-WAIT writes contains. The build added a pointer sentence at AGENTS.md line 299 and a "read-only but under `--asking`" qualifier at line 349, so the person can accept that as built or ask to list it as a ninth exception.

**Every other reason you escalate for:** none.

**What the person should see at the landing**
- SHOWN: `plugins/factory/scripts/landing.py` — `land-check --asking` now records what the question shows in the git common dir (`write_shown()`). A refusal in an agent's session and under autopilot is kept, and the terms (`shown`, `question`, `details`, `typed`) are unchanged (R5).
- SHOWN: D2's behaviour — a first landing has no record and gets no warning. A corrupt record counts as none and adds a warning, and it never blocks the landing.

**For the person at ship**
- Read first: `landing.py` (`write_shown()`, `read_shown()`, `shown_changes()`, `land_blocks()`, `cmd_land_check()`), then the Step 2 paragraph of `plugins/factory/skills/land/SKILL.md` and the AGENTS.md pointer at line 299.
- No published interface beyond what the spec names was touched.

- IMPACT: patch — the landing question now leads with what changed since the last asking and the preview file holds the whole text. Nothing anyone holding the previous release has to do differently.

No `notes.md` exists, so there are no UNDONE items. No irreversible paths were named, so no RECOVER lines.
