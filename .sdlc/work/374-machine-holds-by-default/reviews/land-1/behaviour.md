VERDICT: PASS

## Notes

**End-to-end path.** The spec's live path is a real factory `agent` step on a supported `claude`. That is a paid call which the spec's Verification leaves to the person, so I did not run it. I did not see Claude Code launch the hook or apply its `updatedInput`.

The closest runs, on the rebased tree:
- **Hook through a shell:** I ran it from a git common dir whose path holds a space and parentheses. A `timeout` of 1000 came out as 301000. 800000 was capped at 900000. A call with no `timeout` printed nothing. All three exited 0.
- **The change's named tests:** 71 passed.

**checks.md** (read, not run). I expect all three to pass:
- **The trial switch is gone:** the diff removes the switch and the trial wording. My own search for the word "trial" found only unrelated "trial and error" uses in `docs/REFERENCE.md` and `scripts/metrics.py`.
- **The docs say per command by default:** the doc diff carries every phrase the check looks for, once wrapped lines are joined. That covers `plugins/factory/README.md`, `docs/REFERENCE.md` and `AGENTS.md`.
- **command-timeout has its map entry:** the new `docs/FEATURES.md` line has the shape the pattern expects.

**Suite.** This round's result is `build/land-1.gate.md`: PASS, `./check.sh`. I did not rerun it.

**Not run.** `sdlc.py gate` on a change built by hand, because it would run the whole check. The hand gate's hold and wait cause (R14–R16) rest on their named tests.

## Evidence

$ uv run --group dev python - <<'EOF'
import importlib.util, json, subprocess, tempfile
from pathlib import Path

spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py")
factory = importlib.util.module_from_spec(spec)
spec.loader.exec_module(factory)

with tempfile.TemporaryDirectory() as tmp:
    common = Path(tmp) / "my repo (x)" / ".git"
    common.mkdir(parents=True)
    hook = common / factory.COMMAND_TIMEOUT_HOOK.format("abc123")
    hook.write_text(factory.command_timeout_hook(900000), encoding="utf-8", newline="\n")
    hook.chmod(0o700)
    command = json.loads(factory.hook_settings(hook))["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
    for tool_input in [{"command": "make", "timeout": 1000}, {"command": "make", "timeout": 800000}, {"command": "make"}]:
        call = json.dumps({"tool_name": "Bash", "tool_input": tool_input})
        done = subprocess.run(["sh", "-c", command], input=call, capture_output=True, encoding="utf-8")
        print(tool_input, "| exit", done.returncode, "|", done.stdout.strip(), "|", done.stderr.strip())
EOF

$ uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_machine.py tests/test_hand_gate.py tests/test_gate_queue.py -k 'heredoc_command_holds or redirected_command_holds or captured_prefix_scripts or per_command_session_raises or fallback_session_has_no_timeout or test_command_timeout or command_slots_fall_back or command_slots_are_on or suite_never_reads or main_checkouts_settings or every_settings_source or settings_env_prefix or settings_file_is_read or hand_built_change_that_waits or hand_gates_slots_count or hand_gates_wait_shows or hold_copies_are or hold_that_cant_be_kept or cause_for_a_ticket or cant_be_recorded or switches_cause'

$ git diff f74603be334524e078e93414e3c2ea7b636e8193...HEAD -- docs AGENTS.md plugins/factory/README.md

$ git grep -inw trial -- plugins tests scripts AGENTS.md docs
