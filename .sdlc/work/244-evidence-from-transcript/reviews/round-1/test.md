VERDICT: PASS

Every requirement R1–R12 has a test that fails without it. The gate record reports `Exit: 0`, with plugin validation passing. I ran only the new file, in the foreground.

## Notes

- **Coverage by requirement:**
  - R1: `test_the_evidence_mend_names_each_problem` covers the builder mend, the behaviour mend and the behaviour land-mend. It checks other roles' problems are absent and that the `; ` join holds. It also checks the `PROMPT_PARTS` entry.
  - R2: the portable test reads the recorded fixture. It covers a pass, a non-zero exit, a refusal, an echoed exit, a background call and a call with no result. It also checks that the sub-agent's call and non-Bash tools are left out, and the text-block and no-stream cases.
  - R3: `test_an_echoed_exit_is_the_command_s_own` covers both quote styles, odd spacing, the last `exit:` line winning, and an echo with no output.
  - R4: the tests cover the vouched append and `## Run <k>`, the path mapping for all four reply kinds, and the round-trip with a multi-line command, a backtick, and `## ` and `$ ` lines in output. They also cover the tail and width cuts, and that `forbidden_lines()` finds nothing.
  - R5: the edit test checks that an edited record is not believed, that `forged_records()` names it, and that `RECORD_GLOBS` holds the new pattern.
  - R6: both failure paths are covered, a `_vouch` that raises and a missing stream. The reply is filed, `agent` exits 0, and the fallback matches `read_evidence()`.
  - R7: the typed `exit: 0` that really exited 1 is caught. Never-run, no-section, no-citation, fenced and past-heading cases each have a case. A behaviour check's red is not a problem, but a missing exit still is. An AST test pins `evidence_problems` as the only caller of `read_evidence`.
  - R8: whole-command match, no prefix match, the last run winning across runs, and an echoed suffix.
  - R9: all four reply locations and five old-style replies are compared against `read_evidence()` exactly.
  - R10: the test writes records whose output holds a `DECISION` and a `VERDICT`. It checks `build_round`, `land_round`, `newest_round`, `raised_decisions`, `read_restarts`, the factory_records readers and `gate_kind`.
  - R11: `test_the_exit_rule_is_one_rule` pins both patterns equal. `test_an_exit_with_a_note_is_evidence` covers `exit: 2 (hook refusal)` and an indented `exit: 0`.
  - R12: the test checks the required phrases and that `echo "exit: $?"` and `exit: <n>` are gone, in all three agent files.
- **Check run:** `uv run --group dev pytest -q tests/test_evidence_record.py`, 20 passed.
- **Acceptance checks:** there is no `checks.md`. The spec's Verification keeps its person-only items as prose, so none needs a verdict from me.
- NIT: tests/test_evidence_record.py:293: R10 names `holds()` among the readers that must be unchanged by the records, but `readings()` never calls it. Add `factory.holds("builder", CITES)` and a reviewer-role call. {tests S med}
- NIT: tests/test_evidence_record.py:34: R1's test covers the behaviour land-mend and both mends, but not the resolver's land-mend path if it also fills `${problems}`. A one-line assertion would pin it. {tests S low}
- NIT: tests/test_evidence_record.py:121: the R2 test never asserts that the fixture holds a sub-agent call, so dropping the `parent_tool_use_id` filter could still pass if that entry were removed. Add an assertion on the fixture's `parent_tool_use_id` count. {tests S low}
