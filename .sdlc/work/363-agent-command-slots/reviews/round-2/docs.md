VERDICT: PASS

## Notes

- NIT: AGENTS.md:517: the new `_agent_shell()` clause now comes before "`trackers/command.py`'s copy is pinned to it", so "it" reads as `_agent_shell()` rather than `_sh()`; put the `_agent_shell()` sentence after the two pinned copies, or write "pinned to `_sh()`" {docs S low}
- NIT: docs/CONTRIBUTING.md:95: "It also unsets" follows two sentences about the variable and a real gate, so "It" no longer clearly means `conftest.py`; name it {docs S low}

**Round 1 changes and nits**
- All six round 1 CHANGE points are now done:
  - the wait rules for an agent's command
  - the queue, wait-row and `urgent` lists
  - the `check` note
  - the `child_env()` paragraph
  - the `command` and `shots` use rows in `docs/REFERENCE.md`
  - the build `SKILL.md` wording
- I'm not raising any of the four round 1 nits again, because none is still true:
  - "No pool" is gone from the fallback list in `docs/REFERENCE.md`, and the factory README now says neither way holds anything without a pool.
  - The `cd` and aliases point described the old hook design. The prefix design runs Claude Code's whole script, snapshot and `pwd` included, in one shell.
  - `AGENTS.md` now names `_agent_shell()`.
  - `docs/CONTRIBUTING.md` now covers the trial switch.

**Unsure**
- **`cd` between calls:** `plugins/factory/README.md:330` says a `cd` still carries to the next call. The code supports this, since `pwd -P >| <file>` runs in the same shell as the command.
  - No record I read shows it live. The builder's "cd stays in the call's shell" run used two separate sessions, so it couldn't.
  - `build/round-2.md` says "A `cd` inside one call doesn't carry to the next", which reads as the opposite.
  - One real session running `cd <subfolder>` and then `pwd` would settle it, and could be part of the person's trial run.
- **Heredocs and stdin redirects:** the round 2 behaviour review reports that such Bash calls run without a slot. While that stands, "A Bash call takes the agent's slot" (README:328) isn't true for them. I left it to that code finding, since the fix is in the code. If the code keeps the gap, the README has to say so.

**Done well**
- The *Per-command slots* section gathers the trial switch, the 5-minute wait, exit 75, the fallback conditions, the 2.1.346 floor and the off-marker in one place, and `docs/REFERENCE.md` points to it.
- The use-row text warns that the `agent` row's CPU counts the commands' CPU a second time, and says to size the pool from the `command` line.

**Read**
- **Docs:** the diffs of `AGENTS.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md`, `docs/REFERENCE.md`, `plugins/factory/README.md` and the build `SKILL.md`, plus the surrounding README sections. I searched `README.md` for affected claims and found none.
- **Change records:** `decisions.md`, `build/round-2.md`, my round 1 review, and matching lines of `spec.md`, `plan.md`, `notes.md`, the round 2 behaviour review and the round 2 evidence record.
- **Code:** the diffs of `factory.py` and `tests/conftest.py`, and the builder's `/tmp/p363/e2e.py`, which I read but didn't run.
- **Commands:** `git status`, `git diff`, `grep`, `sed`, `cat` and `ls`. I ran no tests.
