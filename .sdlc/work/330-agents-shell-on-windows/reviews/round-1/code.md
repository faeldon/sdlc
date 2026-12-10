VERDICT: PASS

I found no Critical or Required findings. R1 and R3–R9 each have code and a test, and the round gate's passing run includes `claude plugin validate --strict`, which covers R2. All three shell readers in `metrics.py` use `SHELL_TOOLS`, and `Bash:` names are unchanged. A grep of the scripts found no other reader that filters on the `Bash` tool name.

## Notes

- NIT: plugins/factory/scripts/factory.py:7086: `_claude()`'s docstring still says it returns "the Bash calls it ran" and "whatever a session runs with its `Bash`", but `session_calls()` now returns `PowerShell` calls too; say "shell calls" and "its shell" {docs S low}
- NIT: scripts/metrics.py:235: `SHELL_TOOLS` is defined here and again in `plugins/factory/scripts/evidence.py:858`, and `retro.TOOL_CALL_RE` spells the names a third time, with no test holding them together; one assertion that the three agree would stop a later edit changing only one {tests S low}
- NIT: plugins/factory/scripts/factory.py:9671: the seed gate's preview calls `build_preview()` without `note=`, so on Windows a build approved from a register id shows no shell line in its question. R8 names only `start --for build`, so this meets the spec. I haven't checked whether the seed path shows `start`'s warnings before its first builder run, which would settle whether it matters {robustness S low}

**Done well:**
- The Windows note is added after the 40-line cut, so a long preview can't drop it.
- Each name takes the tool's own prefix, so existing `Bash:` trailers stay byte-identical.
- The R4 test checks the three refusals as well as the accepted run.
- The fixture's `PowerShell` shape is openly marked as assumed rather than captured. The spec's Windows check by a person is still what would confirm it.

**What I ran:** these four tests by name, in the foreground; all 4 passed:
- `test_start_says_it_cannot_tell_the_shell_on_windows`
- `test_a_powershell_tool_name_is_its_command`
- `test_a_powershell_run_is_judged_as_a_bash_run`
- `test_a_powershell_call_is_counted_as_a_bash_one`

I also ran `git status`, `git diff` and greps. I didn't run the gate; I read `build/round-1.gate.md`, which records PASS with `Scope: round`.
