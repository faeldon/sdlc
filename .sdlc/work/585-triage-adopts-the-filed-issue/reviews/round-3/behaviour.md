VERDICT: PASS

Both changes kept from round 2 are fixed, and the checks I read should pass.

## Notes

Nothing here was unrun, and no earlier point is raised again.

- **Security change kept last round (a filer closing their own issue).** It is fixed in two places:
  - `_closes_report` (`sdlc.py:13914-13937`) now reports `filed_unread` when a change takes a seed (its intent has `idea:` or `fixes:`) and its own issue isn't open in the register. The landing already counts `filed_unread` as an `issue` signal.
  - `factory.record_filed_issue` (`factory.py:5814`) writes a hand-opened change's own number to the ledger while the issue can still be read. It is called from `cmd_start` (line 2589) and from the agent path (line 11184).
- **Docs change kept last round (the `filed` sentence).** `REFERENCE.md:1373-1377` now says the entry decides `filed`, the body's mark only adds to it, and `filed_unread` appears with its reason. The factory README's ledger paragraph was updated the same way.
- **Settled points.** I did not raise the R11 body-edit and `adopt` points again.
- **`checks.md`: each of the four sections should exit 0.** I ran only each check's text matches (`grep`) against the files to read them:
  - `intent-leaves-its-own-issue-off-closes`: the exact phrase is in `skills/intent/SKILL.md`. It should pass.
  - `triage-says-it-adopts`: each of the three phrases appears 3 times in `skills/triage/SKILL.md`, and the check needs at least 3. It should pass.
  - `reference-names-the-filed-issue`: `held on that issue itself` and `no second issue` each appear 3 times in `docs/REFERENCE.md`, and the check needs at least 2. `body is never read` and the `kept below` phrase each appear once. It should pass.
  - `contributing-names-the-tracker-calls`: all three strings are in `docs/CONTRIBUTING.md`. It should pass.

## Evidence

- **Gate.** `build/round-3.gate.md` holds a PASS for a `Scope: round` attempt, run as `./check.sh --round`. I did not run the gate again.
- **Named tests.** I ran the four tests the rework added or touched, with two workers (`SDLC_CPUS=2`), and all 4 passed:
  - `test_a_closed_own_issue_is_filed_unread`, which shows a closed own issue gives `filed_unread`;
  - `test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal`, which shows `start` records the number once and the landing still carries `issue` after the issue closes;
  - `test_an_agent_run_records_a_filed_own_issue_without_start`;
  - `test_preflight_names_a_filed_own_issue`.
- **End-to-end path.** The spec's path is `preflight` or `sdlc.py closes`, then the landing's `issue` signal. Those tests run it against a fake GitHub register. I ran no live GitHub call.
- **Code read.** `record_filed_issue` records nothing in these cases:
  - the change takes no seed;
  - the number is already in the ledger;
  - the register isn't on issues;
  - `closes` can't run, or doesn't report the change as filed.

  In the last two cases `filed_unread` still stands.
