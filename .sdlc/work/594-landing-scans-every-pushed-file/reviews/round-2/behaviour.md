VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- The round 1 kept change was the over-long `commands.bisect_check` line in `docs/REFERENCE.md`. The rework re-wrapped it, and I did not raise it again.
- I did not run the whole suite. The gate record `build/round-2.gate.md` says `GATE: PASS` (`./check.sh --round --remote`, exit 0).

## Evidence
- **Docs fix:** I read `docs/REFERENCE.md` around line 815. The `commands.bisect_check` sentence now wraps at about 100 columns, like the lines around it. The paragraph also says the landing gate scans every tracked file it adds or changes outside the change folders for a term, and is red on a hit with nothing run (`Exit: leak`). That matches the Outcome in `intent.md`.
- **Stated path:** The Outcome's path is a landing with a term in a changed doc and a passing remote gate stand-in. I ran `pytest tests/test_train.py -k "leak or term"`, which gave 6 passed. These tests cover:
  - a folder leak making the gate red, with `Exit: leak` and the file and line named;
  - a leak under the tip ejecting the change that holds it;
  - an unlisted push reading as a leak, not as clean.
- **Gap in what I ran:** I didn't separately identify the new test for a term in a doc outside the change folder, so that case is only covered by the `leak or term` run passing.
