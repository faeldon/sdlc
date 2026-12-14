VERDICT: PASS

## Notes

**Kept changes.** The rework made all the ones that touch behaviour or docs:
- **Hook path (code and behaviour):** fixed. The hook command from `hook_settings()` exited 0 through both `sh -c` and `bash -c`, and raised `timeout` from 1000 to 301000. I ran it from a plain path and from paths holding spaces, parentheses, `&`, `$HOME` and quotes.
- **Cap test (test):** the reworked timeout tests passed among the named tests below.
- **Docs:** each of the requested `docs/REFERENCE.md` and factory README edits is in the diff.

**End-to-end path.** The spec's live path is a real factory `agent` step on a supported `claude`. That is a paid call, and the spec's Verification leaves it to the person, so I did not run it. I did not observe Claude Code launching the hook or applying its `updatedInput`. The closest runs are the hook through a shell and the change's named tests (69 passed).

**checks.md** (read, not run). I expect all three to pass:
- **The trial switch is gone:** the diffs remove the trial wording, and a word search for "trial" found only unrelated "trial and error" uses in `docs/REFERENCE.md` and `scripts/metrics.py`.
- **The docs say per command by default:** the README, `REFERENCE.md` and `AGENTS.md` diffs still carry each phrase the check looks for after the rework, once lines are joined.
- **command-timeout has its map entry:** the new `docs/FEATURES.md` line has the shape the pattern expects.

**Suite.** This round's result is `build/round-2.gate.md`: PASS, `./round-check.sh`, `Scope: round`. I did not rerun it.

**Not run.** `sdlc.py gate` on a change built by hand, because it would run the whole check. R14–R16 rest on their named tests.

## Evidence

$ uv run --group dev python - <<'EOF'
import importlib.util, json, subprocess, tempfile
from pathlib import Path

spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py")
factory = importlib.util.module_from_spec(spec)
spec.loader.exec_module(factory)

call = json.dumps({"tool_name": "Bash", "tool_input": {"command": "make", "timeout": 1000}})
for name in ["plain", "my projects", "a repo (x)", "a&b $HOME 'q'"]:
    with tempfile.TemporaryDirectory() as tmp:
        common = Path(tmp) / name / ".git"
        common.mkdir(parents=True)
        hook = common / factory.COMMAND_TIMEOUT_HOOK.format("abc123")
        hook.write_text(factory.command_timeout_hook(900000), encoding="utf-8", newline="\n")
        hook.chmod(0o700)
        command = json.loads(factory.hook_settings(hook))["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
        for how, argv in (("sh", ["sh", "-c", command]), ("bash-through-prefix", ["bash", "-c", command])):
            done = subprocess.run(argv, input=call, capture_output=True, encoding="utf-8")
            print(name, "|", how, "| exit", done.returncode, "|", done.stdout.strip(), "|", done.stderr.strip())
EOF

$ uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_machine.py tests/test_hand_gate.py -k 'heredoc_command_holds or redirected_command_holds or captured_prefix_scripts or per_command_session_raises or fallback_session_has_no_timeout or test_command_timeout or command_slots_fall_back or command_slots_are_on or suite_never_reads or main_checkouts_settings or every_settings_source or settings_env_prefix or settings_file_is_read or hand_built_change_that_waits or hand_gates_slots_count or hand_gates_wait_shows or hold_copies_are or hold_that_cant_be_kept or cause_for_a_ticket'

$ git diff -U1 docs/REFERENCE.md plugins/factory/README.md docs/FEATURES.md AGENTS.md

$ git grep -inw trial -- plugins tests scripts AGENTS.md docs
