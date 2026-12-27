VERDICT: PASS

I found no requirement without a test that fails when the code is missing.

- **R1, a result counts as seen only under the `Skills' cases` head:** `test_a_cases_result_is_seen_only_under_its_own_head` covers it. The old code compared the whole `  - ` line against every line in the block. It would therefore have counted the words under `Shown at landing:` as seen. The test's `elsewhere` assertion expects the result to be unseen, so it fails against the old code.
- **The missing-record constraint:** the same test asserts that `None` and `[]` leave the result unseen.
- **R2, the three docs:** a prose reword has no test that could fail. `AGENTS.md`, the factory README and the `landing.py` docstring now name `agent`, `seed-spec` (`cmd_seed_spec()`) and autopilot's agent (`cmd_autopilot_agent()`), each through `_claude()`. Autopilot's agent is a third place that the intent didn't list, but `AGENTS.md` already says autopilot runs one.
- **The suite:** the gate's record `build/round-1.gate.md` shows PASS on attempts 1 and 2, both `Scope: round`.

## Notes
- The test is marked `portable` and builds its record inline with no shared state.
- I ran `pytest tests/test_land.py -k "seen_only_under or unseen_cases or cases_unseen"`. It passed, 1 test.
- The intent says the same words under another head leave the change "out of the train with its way on". I read `unseen_cases()` only, not its caller. The existing caller handling is unchanged, so I took it as covered.
- There is no `checks.md` for this change.
