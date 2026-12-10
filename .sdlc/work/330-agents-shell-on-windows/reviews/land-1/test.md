VERDICT: PASS

## Notes

**The landing fix.** The person's R1 is done in both places. `README.md` (Install) and `docs/REFERENCE.md` (the paragraph on commands `sdlc.py` runs) now say that Claude Code may use PowerShell or Git Bash for its own commands, and that configured commands still run through Git for Windows' `sh`. A search of tracked files outside `.sdlc/work` found no other claim that Claude Code needs Git Bash or always uses it.

It changes only prose, so I'm not asking for a test. A test in the suite that pinned these sentences could only fail if someone reworded them.

**The rest of the diff.** Each of the spec's R1–R9 still has a test or gate step that would fail without it:

| Requirement | What proves it |
|---|---|
| R1 | `test_an_agent_with_a_shell_has_both` and the updated `AGENT_TOOLS` |
| R2 | `claude plugin validate --strict` in the gate |
| R3 | `test_session_calls_read_powershell_as_bash` |
| R4 | `test_a_powershell_run_is_judged_as_a_bash_run` |
| R5 | The existing `Bash` tests, which the diff doesn't edit |
| R6 | `test_a_powershell_call_is_counted_as_a_bash_one` |
| R7 | `test_a_powershell_tool_name_is_its_command` |
| R8 | `test_start_says_it_cannot_tell_the_shell_on_windows` |
| R9 | `test_agents_with_a_shell_say_which_it_assumes` |

The test nits from round 1 are already recorded in `findings.md` (F4–F8), so I haven't raised them again.

**Checks.** The change has no `checks.md`.

**Gate.** `build/land-1.gate.md` shows PASS for `./check.sh`, the full check, with exit 0 and the tree unchanged. The part of its output kept in the record holds only the plugin validation, so it gives no test count.

**What I ran.** I ran `uv run --group dev pytest -q` on eight named tests in the foreground: the new tests above and `test_agents_have_their_tools_and_nothing_more`. All 8 passed.
