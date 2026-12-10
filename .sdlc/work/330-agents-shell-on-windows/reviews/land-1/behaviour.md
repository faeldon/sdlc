VERDICT: PASS

## Notes

- **The fix you asked for:** `README.md` and `docs/REFERENCE.md` now both say what you asked. Claude Code may run its own commands in PowerShell or Git Bash on Windows, and the commands a host configures run through Git for Windows' `sh`.
- **One limit on that sentence, for the landing (not a rework item, since it is your wording):** it holds for the commands the scripts run (`sdlc.py` and `factory.py` go through `_sh()`). Some configured commands are run by a skill in the session's own shell instead:
  - `/sdlc:ship` runs `commands.check` and `commands.build` itself (`skills/ship/SKILL.md`, steps 1 and 2).
  - `/sdlc:intent` runs `commands.worktree_setup` as `(<command>)` (`skills/intent/SKILL.md`).

  On a session whose shell is PowerShell, I'd expect those to run in PowerShell, not `sh`. I read this from the skill text and did not run it on Windows. The `docs/REFERENCE.md` paragraph opens with "the commands `sdlc.py` runs itself", but its new closing clause and the README sentence say "the commands a host configures" without that limit.
- **checks.md:** the change folder has none, so there is no acceptance check to read.
- **End-to-end path:** the spec's real path is a factory build on Windows with PowerShell, which it leaves to the person. I ran the closest one, the change's own new tests, and all 8 passed.
- **Suite:** the landing gate record (`build/land-1.gate.md`) shows `./check.sh` passing, including plugin validation. I did not run the whole suite again.
- **Not run:** the spec's three person checks need a paid `claude -p` run or a Windows machine. The `PowerShell` stream shape in the test fixture is therefore still assumed, not captured.

## Evidence

$ uv run --group dev pytest -p no:cacheprovider -q tests/test_evidence_record.py::test_session_calls_read_powershell_as_bash tests/test_evidence_record.py::test_a_powershell_run_is_judged_as_a_bash_run tests/test_factory_agent.py::test_start_says_it_cannot_tell_the_shell_on_windows tests/test_skills.py::test_agents_have_their_tools_and_nothing_more tests/test_skills.py::test_an_agent_with_a_shell_has_both tests/test_skills.py::test_agents_with_a_shell_say_which_it_assumes tests/test_metrics.py::test_a_powershell_call_is_counted_as_a_bash_one tests/test_surface.py::test_a_powershell_tool_name_is_its_command
$ tr -s '[:space:]' ' ' < README.md | grep -qF "Claude Code may run its own commands there in PowerShell or in Git Bash; the commands you configure still run through Git for Windows' \`sh\` either way." && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "whichever shell Claude Code runs its own commands in there, PowerShell or Git Bash: the commands a host configures still run through Git for Windows' \`sh\`."
