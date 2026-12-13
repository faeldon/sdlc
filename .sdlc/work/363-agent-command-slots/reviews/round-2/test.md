VERDICT: CHANGES

- CHANGE: tests/test_machine.py:1780: D6's "every settings source the session reads" is only partly tested: dropping the project's `.claude/settings.json` (where a repo commits its `deny` rules), the user's `settings.local.json` or the managed `managed-settings.json` from `settings_sources()` would fail no test, and neither would losing the `~/.claude` default. The fallback cases cover only the user's `settings.json`, the project's `settings.local.json` and a `managed-settings.d` file. Add a test parametrized over all of those sources that puts a Bash rule in each and asserts `bash_rules()` names it, plus one case with `CLAUDE_CONFIG_DIR` unset and `Path.home` pointed at `tmp_path`.

## Notes

- NIT: plugins/factory/scripts/factory.py:7061: [code] a `permissions.allow`, `deny` or `ask` that isn't a list is misread: a string is iterated by character and not named, and a number raises `TypeError`, though D6 counts rules that can't be known as a rule; name the file for any non-list and add both shapes to `test_a_settings_file_is_read_for_bash_rules` {robustness S med}
- NIT: plugins/factory/scripts/factory.py:7101: the wrapper for a session with no change folder (autopilot's planner, a seed's spec-writer) is never built in a test, so passing `--record None` there would fail nothing; assert `command_prefix()` omits `--record` when the plan's `record` is None {tests S low}
- NIT: tests/test_machine.py:1925: the plan's use row at weight 0 for a per-command session is asserted by no test; read `MACHINE_USE` after that session and assert one `agent` row of weight 0 {tests S low}

**Last round**
- Both CHANGEs are done.
  - The session's real wrapper now runs the real `factory.py command-run`, which replaces the removed `command-hook`.
  - `_agent_shell()` is tested for each shell case.
- Both nits are fixed: there is a case at exactly `COMMAND_SLOTS_FROM`, and the audit's `note` is asserted for autopilot and seed sessions.

**Coverage**
- R1 (with D6, D7, D11), R2, R3 as redesigned, R5–R12 and the audit each have a test that would fail without the behaviour. The exception is the source list above.
- R4's hook is gone under D7.
- R13 is covered by the check below, and the docs' wording is left to the docs pass.
- R14 rests on `tests/test_windows.py`.
- `BASH_TOOL_RE` is tested only against the test's own `_tool()` imitation of the Bash tool's script. Saving a real script as a fixture is already one of the person's steps.

**checks.md**
- "The feature map lists command-run" greps one short line-start token that is in the `docs/FEATURES.md` diff. I expect it to pass now, fail without the change and leave the tree unchanged. I did not run it.

**The run**
- `build/round-2.gate.md` records `Verdict: PASS`, `Exit: 0`, `Scope: round`, `Command: ./round-check.sh`. The recorded tail holds no pytest summary, so the gate gives me no test count.
- I ran `uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_machine.py tests/test_gate_queue.py` with `SDLC_CPUS=1`: `271 passed in 154.59s`.
