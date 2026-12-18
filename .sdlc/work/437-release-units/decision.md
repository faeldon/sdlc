DECISION: READY

**Why:** Round 2 is all `VERDICT: PASS`. All three round-1 CHANGE findings were made: the R11 push test against a bare remote, the `portable` marks, and the `REFERENCE.md` sample. The round-2 gate is green (`./check.sh`, exit 0), and the 30 tests in `tests/test_release_units.py` pass. The remaining items are minor nits. Nothing suggests the spec was wrong. The scratch-host run of `/sdlc:release` and `/sdlc:publish` is the person's check, and I judged the rest as if it is done. Every other requirement has a test or a `checks.md` check, so no person's step stands in for a test the repo could run.

**Open items:** none. The round-2 nits are minor and written below under *Each undone item's disposition*.

**Decisions to confirm:**
- SETTLED: D2: R2 says a repo without units sees no change, and `test_no_units_is_todays_release` and the unedited `tests/test_release.py` pin it. Keeping the glob for the implicit unit is what R2 requires.
- SETTLED: D3: R5 says a bad impact blocks only its own units and another unit still releases. R8 releases every unit with a bump. Listing the skipped units under `held`, and refusing only when none is left, follows from both.
- CONFIRM: D1: The build holds every unit when a shim names a unit that doesn't exist. R12 only spells out the no-`unit` case, so this reads a misnamed unit the same way. It is the fail-safe reading, and a typo stops a release and doesn't ship one. The person's yes at the landing is enough.

D4 and D5 are findings, not defaults. See the first item under *For the person at ship*.

**For the person at ship:**
- `spec.md` still opens with the spec-writer's chat line. It also ends with "Open questions — left for you", which are still in the file. Strip both so the approved spec reads clean (D4, D5).
- One of those questions is policy and is yours: no-argument `/sdlc:release` releases every unit with a bump (R8), not only the due ones that the intent's Outcome names. The build follows R8 as the spec writes it. Look at `skills/release/SKILL.md` Step 2 and `cmd_release()`.
- In the diff, look first at `unreleased()` and `cmd_release()` in `scripts/sdlc.py`. These are the multi-unit single commit, the all-or-nothing `restore()` on a failed unit step, and the publish tag push in `cmd_publish`.
- The person's manual check, from the Verification section: in a scratch host with two units, run `/sdlc:release`, then `/sdlc:publish` to a local bare remote. Judge whether each question names every unit, version and tag, and whether the preview shows each unit's notes.
- The new config key `[[release.unit]]` is a published interface. The approved spec's *Contracts touched* covers it, built as approved. It adds one `new` drift line and nothing `breaking` or `refresh`.

- IMPACT: minor — a host can newly declare `[[release.unit]]` tables and release each unit with its own version and tag. A host with no units sees no change.

**Each undone item's disposition:** `notes.md` doesn't exist, so there are no unticked items. The three round-2 nits are carried as seeds:
- UNDONE: tests/test_nits.py:212: anchor only `nits` at a word start, and keep the other words as plain substrings → nit: tests/test_nits.py: loosen only `nits`' word-start anchor {tests S low}
- UNDONE: scripts/sdlc.py:13457: `print_status` builds the list with `c not in untouched`, which is quadratic → nit: scripts/sdlc.py: split `rel["changes"]` once by the `units` key {refactor S low}
- UNDONE: skills/release/SKILL.md:112: say that the repeated question drops `release one unit alone` → nit: skills/release/SKILL.md: say the repeated question drops the one-unit option {docs S low}
- UNDONE: tests/test_release_units.py:222: the `BAD` table's `version_files beside units` case is special-cased twice → nit: tests/test_release_units.py: tidy the special-cased `BAD` case {tests S low}
- UNDONE: tests/test_release_units.py:249: the placeholder-tag case asserts only a prefix → nit: tests/test_release_units.py: assert the full refusal reason for the placeholder tag {tests S low}
- UNDONE: docs/REFERENCE.md:1541-1543: the shim paragraph runs into "A path kept for good…" on one line → nit: docs/REFERENCE.md: start "A path kept for good" on its own line {docs S low}
