VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The spec names no command a person would run, so I ran the closest path: the change's own tests. They cover the mend-cause writer, the classifier, `autonomy_counts` and the retro text, the pinned copies, and the brief assertion. All 89 selected tests passed.
- The gate record for round 1, `build/round-1.gate.md`, reads `GATE: PASS`. I did not run the gate again.
- The behaviour brief, `reviewer-behaviour.md`, no longer names a `cat` of the gate record. It names the record in prose. "A file you read with the Read tool is no command" appears twice, at lines 31 and 97.
- `docs/REFERENCE.md` and `docs/RETRO-SCORECARD.md` each name `mend-causes`.

## Evidence
$ uv run --group dev pytest -q -n 4 tests/test_factory_agent.py tests/test_retro.py tests/test_modules.py tests/test_factory_depth.py -k "cause or mend or autonomy or behaviour or read_leave or stops or pinned or record"
$ grep -n "cat \|in a shell\|Read tool" plugins/factory/agents/reviewer-behaviour.md
$ grep -c mend-causes docs/REFERENCE.md docs/RETRO-SCORECARD.md
