VERDICT: PASS

## Notes

**Trust boundaries the diff touches.** The change only removes things from the environment the plugin hands to host commands, agent sessions and its own `sdlc.py` calls. It adds no input path. Untrusted data enters at one point: the person's own `PATH` and `VIRTUAL_ENV`. `host_env()` filters those and never runs them.

**STRIDE, per boundary:**
- **Tampering / elevation through `PATH`:** `host_env()` drops only entries equal to the running interpreter's `sys.prefix` or inside it, compared as whole paths after `normpath`/`normcase`. The `under` prefix ends in a separator, so `/x/venv2` survives when `/x/venv` is stripped. Empty and relative entries (`.`, `""`) keep their order and position. So nothing new gets ahead in lookup: a command finds what the person's own shell would find, with no new hijack point. When the script isn't in a virtual environment (`prefix == base_prefix`), the environment passes through unchanged.
- **Information disclosure through the new `Python:` line:** this is the one new piece of data written into a committed record, and in this repo committed records are public history. It goes through `_placeholders()` / `factory_records.placeholders()`, which rewrite the clone root, home directory, temp directory and login name, and defuse the shapes the repo's scan refuses. So an interpreter under the home directory is written as `<home>/…`, and no username leaks. Both gate writers (`factory.py` `_gate_step` and `sdlc.py` `cmd_gate`) scrub it.
- **`python_found()`:** it only calls `shutil.which` and runs nothing. On Windows, `which` may look in the current directory, but it only resolves a name and executes nothing found there.
- **Denial of service / spoofing:** none found. The loop markers (`AUTOPILOT_RUN_ENV`, `TRAIN_RUN_ENV`, `ROUND_ENV`) are still removed after `host_env()` in `child_env()`. `UNSET_FOR_SDLC` still applies in `_sdlc()`. The `_handoff` and `_run_own` environment merges still put `HANDOFF_ENV`/`OWN_SCRIPT_ENV` last, so they win as before.

**What I checked:**
- **Every host-command call site in the diff passes `env=host_env()`:** accept, lookup, gate, cases `scope`/`run`, `close_cleanup`, `after_bump`, `prepare`, publish, retro evidence and the command tracker.
- **The new code adds nothing unsafe:** no `shell=True`, no new dependency, no secret.
- **The tracker's copy** gains `import sys` and stays self-contained, as a tracker must.
- **My own session's environment shows the bug:** running from the factory, it carries `VIRTUAL_ENV=…/uv/environments-v2/factory-…`. That is the inherited environment this change stops passing to agent sessions.

**What I ran:** `uv run --group dev pytest -q tests/test_windows.py -k "host_env or python"` exited 0 with 6 passed. The gate record `build/round-1.gate.md` is PASS (scope: round, exit 0).

**Done well:**
- The filter fails safe: it strips nothing outside a virtual environment.
- It leaves a `VIRTUAL_ENV` that names anything else alone, so a person's own virtualenv is respected.
- On Windows, variable names are matched case-insensitively.
- The new record line reuses the existing scrubber instead of adding its own.
