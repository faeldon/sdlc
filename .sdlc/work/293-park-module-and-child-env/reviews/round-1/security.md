I'm finishing the security review of change 293, round 1: the new environment builder and the parking module have been read, and nothing blocking turned up.

VERDICT: PASS

## Notes

**Trust boundaries the diff touches.** Three things come into the factory from outside: the host's commands (`[commands] check`, `build` and `worktree_setup`, `[ui] serve` and `shoot`, all read from the base branch's config), the check's output, which the park reads for `SDLC-BUSY-*` lines, and the environment variables that start and stop a loop (`AUTOPILOT_RUN_ENV`, `TRAIN_RUN_ENV`). The main question is whether a host command or an agent can end up holding those loop variables and run `--by autopilot` or a train's in-loop steps itself.

STRIDE:
- **Spoofing and elevation (a host command or agent acting as part of a loop):** the change narrows this.
  - Before, `_run_setup`, `_serve` and `shots` passed no `env=` at all, and `_run_check` used `share_env()`, which copied the whole environment. Each was safe only because `take_markers()` had already removed the loop variables from the process at start.
  - Now all six start their command with `child_env()`, which leaves the loop variables out whether or not they are still set.
  - The new test `test_every_host_command_gets_child_env` fails on any `subprocess.run` or `Popen` that starts a host command or `claude` without an `env=` built by `child_env()`, and `test_one_env_builder` checks that only one function builds such an environment.
  - Run in an agent session, `child_env()` gives the same result as the old `agent_env()` did. It is still built from the worktree's `load_config(...)["gate_jobs"]`, and that value comes from the base branch, so a change can't set its own share.
- **Tampering with the park:** the code was moved, not rewritten. Comparing the removed lines of `factory.py` with `parking.py` shows only `factory.`-prefixed references, the module docstring, the loader and the binding have changed.
  - Before a park counts, `runs/parked.md` must still be vouched for in the records ledger.
  - Its deadline is still cut to the base branch's `[park] deadline` (`capped_park()`), so a change can't give itself a longer park.
  - The host's busy fields still go through the same control-character stripping before they are written.
- **Information disclosure:** no environment is logged or written into a record. `child_env()` passes the same variables the old code did, minus the loop variables.
- **Denial of service:** the timeouts are unchanged (`GATE_TIMEOUT`, `SETUP_TIMEOUT`, `SHOT_TIMEOUT`, `AGENT_TIMEOUT`), and `park --wait` still has an upper bound.

**What the new module does not do.** `parking.py` starts no subprocesses and doesn't use `shell=True` or `eval`. It imports only `re`, `sys`, `time`, `datetime` and `pathlib`. Its one write goes through `newline="\n"` after `_vouch()`, and its one delete removes a park record that is checked first. It is loaded by its file path, like the factory's other modules.

**Low/Info:** git calls in `landing.py` still build their environment as `{**os.environ, "GIT_EDITOR": "true"}`. The intent leaves git deliberately to `take_markers()`, as the `child_env()` docstring says, so this is not a finding.

**What I checked:**
- Read the intent, the full diff of `factory.py`, `landing.py` and `run_state.py`, and the removed `share_env()` and `agent_env()`.
- Searched `parking.py` for subprocess calls, environment access and file writes.
- Compared the moved lines with the removed ones.
- Read the names of the new tests in `tests/test_modules.py`.
- The gate record `build/round-1.gate.md` is PASS (`./check.sh`, exit 0). I did not run the gate.

**Done well:** what used to rely on one step at startup is now checked in two places, by the shared builder and by a test that fails when a new host command bypasses it.
