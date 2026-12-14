VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/factory.py:7564: `hook_settings()` passes the hook wrapper's path as an unquoted shell command (`str(hook)`), so for a repo whose path holds a space the hook exits 127 (`sh: .../my: No such file or directory`) and the call's `timeout` is never raised. That breaks spec R7/R8 and the intent's "a held command's wait for a slot never counts against a timeout the model set". Quote it (`shlex.quote(str(hook))`) and have a test run the hook command through `sh -c` from a path with a space; `test_a_per_command_session_raises_its_calls_timeouts` runs `[str(hook)]` with no shell, so it can't see this.

## Notes

**End-to-end path.** The spec's own live path is a real factory `agent` step on a supported `claude`. That is a paid call, and Verification leaves it to the person, so I did not run it. The closest runs:
- The change's named tests for R1–R3, R5–R16: 66 passed.
- `command-timeout` fed a Bash call on stdin: it raised `timeout` from 1000 to 301000 and gave no `permissionDecision`.
- The hook command from `hook_settings()`, run through `sh -c` as a command hook is, from a directory with a space in its name: exit 127, the failure above. That Claude Code runs a command hook through a shell comes from its documented behaviour; I did not observe it in a live session.

**checks.md**, read and not run; I expect all three to pass:
- *The trial switch is gone*: the diff removes the constant, the variable and the wording. A search for the word "trial" under `plugins`, `docs`, `AGENTS.md`, `scripts` and `tests` found only unrelated uses in `docs/REFERENCE.md` and `scripts/metrics.py`.
- *The docs say per command by default*: the README, `REFERENCE.md` and `AGENTS.md` diffs each carry the phrases the check looks for, once whitespace is collapsed.
- *command-timeout has its map entry*: the new `docs/FEATURES.md` line has the shape the pattern expects.

**Suite.** The result for this round is `build/round-1.gate.md`: PASS, `./round-check.sh`, scope round. I did not rerun it.

**Not run.** `sdlc.py gate` on a hand-built change, because it would run the whole check. R14–R16 rest on their named tests.

## Evidence

$ uv run --group dev pytest -q tests/test_machine.py tests/test_hand_gate.py -k 'heredoc_command_holds or redirected_command_holds or captured_prefix_scripts or per_command_session_raises or fallback_session_has_no_timeout or test_command_timeout or command_slots_fall_back or command_slots_are_on or suite_never_reads or main_checkouts_settings or every_settings_source or settings_env_prefix or settings_file_is_read or hand_built_change_that_waits or hand_gates_slots_count or hand_gates_wait_shows or hold_copies_are'
$ printf '%s' '{"tool_name":"Bash","tool_input":{"command":"make","timeout":1000}}' | uv run --quiet --script plugins/factory/scripts/factory.py command-timeout --max 900000
$ uv run --group dev python - <<'EOF'
import importlib.util, json, subprocess, tempfile
from pathlib import Path

spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py")
factory = importlib.util.module_from_spec(spec)
spec.loader.exec_module(factory)

with tempfile.TemporaryDirectory() as tmp:
    common = Path(tmp) / "my projects" / "repo" / ".git"
    common.mkdir(parents=True)
    hook = common / factory.COMMAND_TIMEOUT_HOOK.format("abc123")
    hook.write_text(factory.command_timeout_hook(900000), encoding="utf-8", newline="\n")
    hook.chmod(0o700)
    command = json.loads(factory.hook_settings(hook))["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
    call = json.dumps({"tool_name": "Bash", "tool_input": {"command": "make", "timeout": 1000}})
    done = subprocess.run(["sh", "-c", command], input=call, capture_output=True, encoding="utf-8")
    print("command:", command)
    print("exit:", done.returncode)
    print("stdout:", done.stdout)
    print("stderr:", done.stderr)
EOF
