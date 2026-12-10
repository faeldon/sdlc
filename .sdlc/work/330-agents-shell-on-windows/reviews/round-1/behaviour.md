VERDICT: PASS

## Notes

- **checks.md:** the change folder has none, so there is no acceptance check to read. There is no `decisions.md` either.
- **End-to-end path:** the real path is a factory build on Windows with PowerShell as the primary shell, which the spec leaves to the person. I ran the closest path, the change's own new tests:
  - The `PowerShell` stream fixture reads as four calls in order, with exits 0, 1, none (background) and 0.
  - A record written from those calls passes the green citation and refuses the never-run, red and background ones.
  - Metrics give `PowerShell:` names and count the test runs, shell writes and errors.
  - The retrospective's surface reads `PowerShell:sdlc.py:vet` as `vet`.
  - With the platform patched to `win32`, `start --for build` warns and ends its preview with the shell line. With `darwin` it does neither, and it never runs `claude`.
  - The eight agents hold both shells.
- **Manifest:** the factory plugin validates with `--strict`. Its one warning is the missing icon, which is about `plugin.json` and not the agents' `tools:`. The gate record (`build/round-1.gate.md`, scope: round, PASS) also shows validation passing.
- **Not run:**
  - The spec's three person checks need a paid `claude -p` run or a Windows machine. The `PowerShell` stream shape in the fixture is therefore still assumed, not captured, and the test's docstring says so.
  - I didn't run the whole suite or `-m portable`. The gate record is this round's suite result.

## Evidence

$ uv run --group dev pytest -p no:cacheprovider -q tests/test_evidence_record.py::test_session_calls_read_powershell_as_bash tests/test_evidence_record.py::test_a_powershell_run_is_judged_as_a_bash_run tests/test_factory_agent.py::test_start_says_it_cannot_tell_the_shell_on_windows tests/test_skills.py::test_agents_have_their_tools_and_nothing_more tests/test_skills.py::test_an_agent_with_a_shell_has_both tests/test_skills.py::test_agents_with_a_shell_say_which_it_assumes
$ uv run --group dev pytest -p no:cacheprovider -q tests/test_metrics.py::test_a_powershell_call_is_counted_as_a_bash_one tests/test_surface.py::test_a_powershell_tool_name_is_its_command tests/test_factory_docs.py::test_docs_is_a_reviewer_on_sonnet
$ claude plugin validate --strict plugins/factory
