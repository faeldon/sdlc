I've checked the round 2 rework: all three kept changes and the handed-over nit are done. I'm writing the verdict now.

VERDICT: PASS

- NIT: plugins/factory/skills/land/SKILL.md:193: the new sentences are joined onto one line of about 160 characters, unlike the wrapping around them {style S low}

## Notes

**Scope of this round.** I reviewed the three reworked paths (`AGENTS.md`, `plugins/factory/scripts/landing.py`, `tests/test_land.py`), checked that each kept change was made, and checked the nit handed to the builder. The rework adds no new trust boundary. The only untrusted input is still `sdlc-factory-land-shown.json` in the git common dir, and round 1's analysis of it still holds: a forged record can change the "what changed" lead, but never `shown`, `question`, `details` or `typed`.

**The kept changes, all made:**
- **The `−` side and repeated items.**
  - `test_land_check_names_a_line_gone_and_one_changed` (tests/test_land.py:7730) removes a `- SHOWN:` note and asserts the exact `0 added, 1 gone` line with `  − Shown at landing: a test may flake`. It then rewords a note and asserts `1 added, 1 gone` with one `+` line and one `−` line.
  - `test_two_copies_of_an_item_count_as_two` (:7762) asserts that twice-then-once is one gone and once-then-three-times is two added.
- **An entry missing `lines`.** `test_a_broken_shown_record_is_a_warning_never_a_refusal` (:7524–7540) now covers a record with the right top-level keys whose entry has no `lines`, and one whose entry isn't a dict. In each case `read_shown()` returns no record and a warning, and `land-check` exits 0 with a warning.
- **The AGENTS.md pointer.** The sentence after "the three writes made with no WAIT" names `land-check --asking`, `LAND_SHOWN`, `write_shown()`, and its refusal in an agent's session and under autopilot. Line ~349 now says "read-only but under `--asking`".

**The handed nit is fixed.** In `read_shown()`'s `entry()` (landing.py:972–976), `isinstance(e, dict)` is now checked before `e.get`. The test's non-dict entry case covers it, and the builder's report shows it failing before the fix.

**Medium, carried from round 1's notes (not new, and no CHANGE).** `read_shown()` catches only `(OSError, ValueError)` around `json.loads` (landing.py:966). A deeply nested record raises `RecursionError` and fails `land-check` outright instead of giving a warning. Fix: add `RecursionError` to the `except` tuple. It stays Medium because only a same-user process can write the file, and deleting the file recovers.

**Still true from round 1.** SKILL.md:193 is still one line of 157 characters (`stop. Ask its \`question\` literally, …`), so I raised the nit again above.

**What I checked.**
- I read the round 1 security review, the round 2 build report and file list, and the gate record (`build/round-2.gate.md`: PASS, `Scope: round`, `./check.sh --round`, exit 0).
- I read the `AGENTS.md` diff, `read_shown()` and `shown_changes()` in landing.py, and the new and widened tests (tests/test_land.py:7513–7802).
- I measured the lengths of SKILL.md's added lines.
- I ran no tests and not the gate.
