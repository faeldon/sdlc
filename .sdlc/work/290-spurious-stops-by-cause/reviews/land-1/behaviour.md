VERDICT: PASS

The change does what the spec says on the paths I ran. No `checks.md` exists for this change, so there are no acceptance checks to read.

## Notes
- **Brief:** `plugins/factory/agents/reviewer-behaviour.md` no longer tells the reviewer to run a `cat` of the gate record. It names the record in prose and says to read it. `tests/test_factory_depth.py` asserts `cat .sdlc/work` is absent from the brief.
- **Cause recording:** the `agent` command in `factory.py` computes the causes from the stop's problems before the session runs. It writes the `runs/mend-causes` line just before the `runs/mended` line. `runs/mended` keeps its old shape. A failed session writes neither line, which `test_a_mend_records_its_cause_beside_its_line` covers.
- **Retro:** `autonomy_counts()` in `factory_records.py` reads the cause lines and counts each mend under every cause it names. A mend with no cause line counts as `unknown`, and an unrecognised token counts as `other`. `retro.py` adds `by_cause` and `by_role` to `spurious_stops`, ordered commonest first with `unknown` last, and prints them on the report line.
- **Tests:** the selected tests for causes, mends, stops and the pinned copies pass (57 passed). The gate record for round 1, `build/round-1.gate.md`, reads `GATE: PASS`. I did not rerun the whole suite.
- **Cause-name copy:** the cause-name tuple is duplicated in `factory.py` and `factory_records.py`. `tests/test_modules.py` was updated to pin the copies.
- **Could not run:** I did not run an end-to-end `retro` against real history. It would need real `Close` commits that carry `runs/mend-causes` lines, and none exist yet.

## Evidence
$ uv run --group dev pytest -q tests/test_factory_agent.py tests/test_retro.py tests/test_land.py tests/test_modules.py -k "cause or mend or stops or pinned or copies"
$ grep -n "cat \`\|gate.md" plugins/factory/agents/reviewer-behaviour.md; grep -rn "behaviour" tests/*.py | grep -n "cat" | head
