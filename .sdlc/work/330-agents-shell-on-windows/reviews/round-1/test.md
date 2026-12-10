VERDICT: PASS

## Notes

Each of R1–R9 has a test or gate step that would fail without it.

| Requirement | What proves it |
|---|---|
| R1 | `test_an_agent_with_a_shell_has_both`, the updated `AGENT_TOOLS` in `test_agents_have_their_tools_and_nothing_more`, and the `tools:` line in `test_docs_is_a_reviewer_on_sonnet` |
| R2 | `claude plugin validate --strict` for both plugins, shown passing in the gate record |
| R3 | `test_session_calls_read_powershell_as_bash` (order, exits, the background reason, the sub-agent's call left out) |
| R4 | `test_a_powershell_run_is_judged_as_a_bash_run` (the green call accepted; never-ran, red and background each refused) |
| R5 | The existing `Bash` tests are unedited; the test diff only adds to them |
| R6 | `test_a_powershell_call_is_counted_as_a_bash_one` (names, `test_runs`, `shell_edits`, `tool_errors`, ship's `checks` and `checks_failed`) |
| R7 | `test_a_powershell_tool_name_is_its_command` |
| R8 | `test_start_says_it_cannot_tell_the_shell_on_windows` (both platforms, refusals unchanged, `claude` never run) |
| R9 | `test_agents_with_a_shell_say_which_it_assumes` |

- NIT: tests/test_factory_agent.py:1634: R8's test uses only a short preview, so it would still pass if the note went in before the 40-line cut, which would drop it from a long upgraded preview; call `build_preview(..., note=SHELL_UNKNOWN)` with a spec over `PREVIEW_LINES` and assert the last line is the note {tests S med}
- NIT: tests/test_metrics.py:1792: the docstring says background runs are counted, but no `PowerShell` call in the test runs in the background and `bg` is never asserted, though R6 names `bg=` {tests S low}
- NIT: tests/test_skills.py:1521: `"the Bash tool" not in text` reads the unjoined prose, so the phrase would pass if it wrapped across two lines; join and squeeze whitespace first {tests S low}
- NIT: tests/test_skills.py:1514: nothing asserts R9's bullet that `EVIDENCE_NOTE` names both `Bash` and `PowerShell` {tests S low}
- NIT: tests/test_surface.py:217: the `PowerShell:factory.py:check` trailer is written but never asserted, so R7's `factory.py` half is not checked {tests S low}

**Checks:** the change has no `checks.md`.

**Fixture:** the `PowerShell` stream shape is assumed rather than captured from Windows. The test docstring, the spec's Verification and `notes.md` all say so.

**Gate:** `build/round-1.gate.md` shows PASS with `Scope: round`, exit 0 and the tree unchanged. Its 80-line tail holds only the validate output, so it gives no test count. The builder's report claims 5421 passed and 55 skipped for the full gate; I did not rerun that.

**What I ran:** `uv run --group dev pytest -q` on the seven new tests, each named, in the foreground: 7 passed.
