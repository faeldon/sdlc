VERDICT: PASS

## Notes
- `intent-leaves-its-own-issue-off-closes`: I expect it to pass. The phrase is in `skills/intent/SKILL.md`, and I counted 1 match.
- `triage-says-it-adopts`: I expect it to pass. `skills/triage/SKILL.md` has 3 matches each for "held on that issue itself", "no second issue" and "labelled with its kind". The check needs at least 3 of each.
- `reference-names-the-filed-issue`: I expect it to pass. `docs/REFERENCE.md` has 3 matches each for "held on that issue itself" and "no second issue". The check needs at least 2 of each. "body is never read" and "kept below `<!-- sdlc:filed -->`" each match once.
- `contributing-names-the-tracker-calls`: I expect it to pass. `docs/CONTRIBUTING.md` has one match each for `issue(number)`, `close=None, label=True)` and `keep_from`.
- I did not run the whole suite or `check.sh`. I took the gate's result from `build/land-2.gate.md`, which reads `GATE: PASS`. The resolver's own note says its pytest pass was not recorded by the script, so the gate record is what the suite result rests on.

## Evidence
I read `build/land-2.md` and `build/land-2.gate.md`. The resolver said `tests/test_land.py` had no conflict markers left, and it made no edits. The gate record's overall line is `GATE: PASS`. Its first attempt was a `Scope: bisect` failure, which lands nothing.

The spec describes no CLI to run, so I ran the closest path, the tests that exercise it. I ran `pytest -n 2 tests/test_register_github.py tests/test_land.py -k "filed or adopt or seed_label or sync_keeps"`. This covers adoption, the stop-and-resume path, reading an adopted issue as its seed, and `sync` keeping the filer's title. It also covers the `issue` risk signal at landing (`test_a_filed_own_issue_is_an_issue_signal`) and the merged `test_land.py` block. All 35 tests passed.

I also ran the grep conditions from the four `checks.md` sections and counted the matches above. I did not run `checks.md` itself.
