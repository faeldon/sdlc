VERDICT: PASS

- FINDING: The intent asks for AGENTS.md, the factory README and `landing.py`'s docstring to say `agent` and `seed-spec` are where `factory.py` runs a `claude` session. The reworded text says `agent` calls `cmd_seed_spec()` and `cmd_autopilot_agent()`. In `factory.py` they are separate dispatch branches of `agent`'s function, at lines 12375 and 12382. That fits the "reached from `agent`" wording. The wording differs slightly from the intent's "both through `_claude()`", so it's worth a glance.

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The spec names no command a person would run. I ran the closest path, the change's own test.
- The gate record `build/round-1.gate.md` is PASS. I didn't run the gate again.

## Evidence
I read the diff against 8fa7f01. It touches `landing.unseen_cases()`, a new test, AGENTS.md and the factory README. The rest is change-folder records.

`unseen_cases()` now builds `seen` from `block_items()` over the recorded block. It keeps only items whose head is `Skills' cases` and compares each result line bare of its `  - `. A missing record or entry leaves every result unseen, as the intent requires.

I ran `uv run --group dev pytest tests/test_land.py -k "seen_only_under or single_line_land_blocks"`. It gave 2 passed, exit 0. The new test, `test_a_cases_result_is_seen_only_under_its_own_head`, covers four cases:
- The same words under a `Shown at landing:` head are unseen.
- The same words under `Skills' cases` are seen.
- No record leaves the result unseen.
- An empty record leaves it unseen.

I didn't run the test against the old code. Under the old code, the `Shown at landing:` case would have counted the line as seen, since it only checked whether the line was anywhere in the block.

The docs match the code: both `cmd_seed_spec` and `cmd_autopilot_agent` exist in `factory.py` and are dispatched from `agent`.
