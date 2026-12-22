VERDICT: CHANGES

- CHANGE: .sdlc/work/529-check-timeout-says-so/checks.md: section *The skills name a timeout* greps the several-word phrase `timed out and at what limit` as one line of `plugins/factory/skills/build/SKILL.md` (now line 695), so a rewrap fails the check while the text is still there. `Timed out: <name>` in `plugins/factory/README.md` has the same weakness. Grep a short token, or join the file's lines and squeeze its spaces first, for example `tr '\n' ' ' < plugins/factory/skills/build/SKILL.md | tr -s ' ' | grep -q 'timed out and at what limit'`.

## Notes

- NIT: tests/test_train.py:1469: the existing stacked-failure test asserts only `acceptance checks failed` and the record's path, so R11's "a real failure keeps today's sentence word for word" isn't pinned; dropping `: ship it by hand` from the accept-failure reason looks like it would pass. Assert the whole sentence in a test {tests S med}

**Coverage:** every other requirement maps to a test or check that would fail without the change, apart from R11's preserved sentence above.

| Requirements | Proved by |
|---|---|
| R1 | the range test in `test_config_resolution.py` |
| R2–R7 | the new cases in `test_acceptance.py`, using short sleeps against a committed limit and a stand-in that records the limit |
| R8, R10, R14, R16 | `test_land.py`, including the whole record text for a passing and a failing attempt |
| R9 | the new record in `test_modules.py`, with an indented `Timed out:` line in the output |
| R11, R12 | the two-change train in `test_train.py`, both ways on, plus the case with a second fault |
| R13 | `land_batch()` in `test_autopilot.py` |
| R15 | limit added, changed, removed, never set and kept, through `checks_clearance()` and the prompt |
| R17, R18 | the two `checks.md` sections, and `READS_CONFIG` |
| R19 | the gate |

**`checks.md`** (read, not run):
- *The limit is documented*: I expect it to pass on this build and fail on a revert. The tokens it greps are present, and the old `within 300 seconds` line was in `HEAD`. It only reads files.
- *The skills name a timeout*: I expect it to pass on this build and fail on a revert. It only reads files, but needs the fix above.

**Run:** I ran no tests, since no finding rests on one. `build/round-1.gate.md` records `./check.sh --round` with `Verdict: PASS`, `Exit: 0`, `Scope: round` and `Tree: unchanged`. Its last 80 lines are plugin validation output, so the test count isn't in the record.
