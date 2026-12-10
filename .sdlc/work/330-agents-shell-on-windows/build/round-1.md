All nine requirements are built and nothing is committed. The one citation the script refused, the ten-file test run, has now been rerun on its own with no pipe: 1442 passed, the same as before. The other three commands I cite were already run unpiped. The full gate passed: 5421 tests passed, 55 skipped, and `claude plugin validate --strict` passed for both plugins. Its only warning is the missing plugin icon, which was already there.

## Slices built

1. **Evidence reader (R3–R5).** `evidence.py` has a new `SHELL_TOOLS = ("Bash", "PowerShell")`, and `session_calls()` now reads a `PowerShell` call the same way it reads a `Bash` call. Nothing else in how results are read changed, and the record's format is unchanged. A new fixture, `tests/fixtures/stream-powershell-calls.jsonl`, holds a green call, a red call, a background call, a sub-agent's call and one `Bash` call.
2. **Metrics and retro (R6, R7).** `metrics.py` also has `SHELL_TOOLS`. `_behaviour()`, `_prompt_name()` and `read_events()`'s check detection all use it. A name is led by the shell's own name, so `Bash:` names are byte-for-byte as before and the new form is `PowerShell:git:push`. In `retro.py`, `TOOL_CALL_RE` now accepts either prefix.
3. **`start`'s note (R8).** `factory.py` gains `SHELL_UNKNOWN` and `shell_note(platform)`. On Windows, `start --for build` adds the line to `warnings`, and `build_preview(note=)` puts it last, after the 40-line cut. It never runs `claude`, and it refuses nothing.
4. **Agents and docs (R1, R2, R9).** The eight shell agents now list `Bash, PowerShell`. Each has the same **Your shell.** paragraph:
   - the commands shown are POSIX;
   - under PowerShell, run each command you'll cite as its own call;
   - wait with a bounded PowerShell loop, and never echo `$?`.

   "the Bash tool" became "your shell tool". The "join them with `&&`" line in the builder and resolver now says "under `Bash`". `EVIDENCE_NOTE`, `evidence.py`'s docstring, the factory README and `docs/REFERENCE.md` now name both shells and the `PowerShell:` form.

## Tests added, and what they prove

| Test | Requirement | What it proves |
|---|---|---|
| `test_session_calls_read_powershell_as_bash` | R3 | Four calls in order, exits `0, 1, None, 0`; the sub-agent's call is left out |
| `test_a_powershell_run_is_judged_as_a_bash_run` | R4 | Citing the green run passes; "never ran", "red" and "no exit" are each refused as they would be for `Bash` |
| `test_a_powershell_call_is_counted_as_a_bash_one` | R6 | `Sdlc-Calls` names, `test_runs`, `shell_edits`, and checks counted in a `/sdlc:ship` session |
| `test_a_powershell_tool_name_is_its_command` | R7 | `PowerShell:sdlc.py:vet` counts as uses of `vet` |
| `test_start_says_it_cannot_tell_the_shell_on_windows` | R8 | Warning and last preview line on Windows only; refusals unchanged; the stand-in `claude` is never run |
| `test_an_agent_with_a_shell_has_both` | R1 | Every agent lists both shells or neither |
| `test_agents_with_a_shell_say_which_it_assumes` | R9 | Same paragraph in all eight; no "the Bash tool"; both docs show `PowerShell:` |
| `AGENT_TOOLS` and `test_factory_docs.py:65` | R1 | Updated to the new tool lists |

Each new test failed for the expected reason before its fix:
- the two evidence tests: "the session never ran it";
- metrics: the calls were lumped as `PowerShell=4`;
- surface: 0 uses instead of 2;
- start: `SHELL_UNKNOWN` didn't exist yet;
- skills: arbiter had no `PowerShell` and no paragraph, and the README had no `PowerShell:`.

The existing `Bash` fixture tests pass unedited (R5).

## Named runs

- The nine new and updated tests: 9 passed.
- Ten touched test files together, rerun unpiped: 1442 passed.
- `ruff check` and `ruff format --check`: clean.
- The full gate through `factory.py check 330`: 5421 passed, 55 skipped, and validation passed.

## Changes to `plan.md`

The plan was written before the code. One change after: the R6 line now says the `check` event is proven in a `/sdlc:ship` session. `read_events()` only makes that event from a person's own sessions, not from a factory role's run.

## Left in `notes.md`

- `[ ]` `_shell()` doesn't catch PowerShell's own commands that write files (`Set-Content`, `Out-File`), so `shell_edits=` undercounts on Windows.
- `[ ]` The PowerShell fixture's shape is assumed, not captured. It should be replaced with a real Windows capture when you run the spec's Verification.

- PERSON: run the spec's Verification on Windows with PowerShell as the primary shell (`claude -p --agent sdlc-factory:builder` lists `PowerShell`, and a small factory build reaches the landing with `PowerShell` calls in its evidence record), and compare one green, one red and one background call against the fixture, the maintainer
- PERSON: on macOS or Linux, confirm `claude -p --agent sdlc-factory:builder "Reply with only the exact names of the tools available to you"` lists `Bash` and gives no error about `PowerShell`, the maintainer
- UNTESTABLE: none

No decisions raised.

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py::test_session_calls_read_powershell_as_bash tests/test_evidence_record.py::test_a_powershell_run_is_judged_as_a_bash_run tests/test_metrics.py::test_a_powershell_call_is_counted_as_a_bash_one tests/test_surface.py::test_a_powershell_tool_name_is_its_command tests/test_factory_agent.py::test_start_says_it_cannot_tell_the_shell_on_windows tests/test_skills.py::test_an_agent_with_a_shell_has_both tests/test_skills.py::test_agents_with_a_shell_say_which_it_assumes tests/test_skills.py::test_agents_have_their_tools_and_nothing_more tests/test_factory_docs.py::test_docs_is_a_reviewer_on_sonnet
$ uv run --group dev pytest -q -n auto tests/test_evidence_record.py tests/test_metrics.py tests/test_surface.py tests/test_skills.py tests/test_factory_agent.py tests/test_factory_docs.py tests/test_factory_depth.py tests/test_modules.py tests/test_windows.py tests/test_feature_map.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 330
