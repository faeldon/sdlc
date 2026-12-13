VERDICT: CHANGES

- CHANGE: [context] plugins/factory/README.md:315-323: it says "A full pool never fails a step: it waits its turn, printing …", that a step waits up to `SLOT_WAIT` (an hour), and that past it "an agent reports a problem". This contradicts the new lines 303-305. With per-command holds, a command prints nothing while it waits, gives up after 5 minutes (`COMMAND_WAIT`) and exits 75 without running. Edit: say the printing, the hour and the agent's `problem` apply to every step except an agent's command, which follows the rule above. Only a fallback session, or a UI review's screenshots, prints the agent's waiting line or reports the problem.
- CHANGE: [context] plugins/factory/README.md:333 (also 357 and 375): the lists of waiting steps and of steps that add a `machine-waits.jsonl` row name "an agent session", and line 375 says `urgent` moves "its gates and agent sessions" ahead. With per-command holds a session never waits. Its commands queue, leave tickets and add wait rows, as a UI review's screenshots do. Edit: in all three places write "an agent's command (under the fallback, its session)", and name the screenshots in the two lists.
- CHANGE: [context] plugins/factory/README.md:404-405: `check` holds "a gate's weight in the machine's pool less what the agent's own session holds". With per-command holds the session holds nothing; the slot subtracted is the one held by the command running `check`. Edit: "less what the command that runs it (under the fallback, the agent's session) already holds". Line 314-315 already words it this way.
- CHANGE: [context] plugins/factory/README.md:1096-1097: `SDLC_CPUS` is set "for the check, the build and `claude` alone", and an agent's `SDLC_MACHINE_HELD` is left out. `command-run` now gives each agent command `child_env()` with both `SDLC_CPUS` and `SDLC_MACHINE_HELD` set (`cmd_command_run()`). Edit: add "and for each command `command-run` runs, which is also told the weight it holds in `SDLC_MACHINE_HELD`".
- CHANGE: [context] docs/REFERENCE.md:2175-2182: the list of steps that add a `machine-use.jsonl` row ends at "an agent session", and nothing says what that row now holds. With per-command holds, each command adds its own `command` row (so a `Sdlc-Use: command` line), and a UI review's screenshots add a `shots` row. The session's `agent` row records `weight` 0, so its `slots=` is 0, yet its `nested` is the agent's weight although no caller held anything (`agent_hold()` passes `held=weight`). A person sizing `[machine] slots` from the `agent` line would read it wrong. Edit: add the two steps to the list. Say that a per-command session's row has `weight` 0, with `nested` carrying the weight its commands take, and that its CPU includes its commands', which their `command` rows count again.
- CHANGE: [context] plugins/factory/skills/build/SKILL.md:127: "Every heavy step from every worktree, gates and agent sessions alike, takes its weight from the base branch's pool". An agent session no longer does; each of its commands does, except under the fallback. Edit: "gates and agents' commands alike".

## Notes

- NIT: docs/REFERENCE.md:306: "no pool" is listed among the cases where "the session holds its slot", but with no pool there is no slot and nothing is held; README.md:307 has the same wording {docs S low}
- NIT: plugins/factory/README.md:302: it doesn't say that each wrapped command runs in a child shell, so a `cd` no longer carries to the agent's next call, and shell aliases and functions aren't seen. Only the spec says so {docs S med}
- NIT: AGENTS.md:514: "never `shell=True`, but `_sh()`" reads as if `_sh()` were the only shell launcher. `_agent_shell()` is now a second one, for an agent's own command only, as its docstring says {docs S low}
- NIT: docs/CONTRIBUTING.md:95: `SDLC_NO_MEMORY_READING` is named here as the suite's own switch; `SDLC_NO_COMMAND_SLOTS` is its new twin, so far explained only in `conftest.py` and `factory.py` {docs S low}

**Done well**
- AGENTS.md states the new rule in one clause and points at the functions, including the fallback.
- REFERENCE.md and the factory README agree on the fallback conditions and the version floor (2.1.326), and both match `command_slots()`.
- The README's account of the 5-minute wait, exit 75, the off-marker file and the `note` matches the code.
- Both new FEATURES entries describe what the code does.

**Read**
- **Docs:** AGENTS.md, the changed and related parts of docs/REFERENCE.md and plugins/factory/README.md, and the docs/FEATURES.md diff. I searched README.md and docs/CONTRIBUTING.md for affected claims and read only the matching parts; README.md has none.
- **Change:** intent.md, spec.md, plan.md, decisions.md, the gate record (PASS, round scope), and the diffs of `factory.py`, `conftest.py` and `test_modules.py`.
- **Commands:** `git status`, `git diff`, `grep` and `sed`. I ran no tests.
