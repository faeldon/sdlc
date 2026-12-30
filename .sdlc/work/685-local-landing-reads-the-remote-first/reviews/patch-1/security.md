VERDICT: PASS

- PREEXISTING: scripts/closing.py:1598: a local close keeps no record of the commands its `--check` question named. The run compares against the local base as it stood when the run started (`before`), and `--check` read the base at an earlier moment. Anything that moves the local base between the two bypasses the D4 refusal, and the run then executes the new `land_deploy` or `close_cleanup` under a yes given for the old ones. Three things can do that: another change's `new --worktree`, `base` or `resolve`, which run `pull_base()` before their WAIT; another local close; or a concurrent pull just before `_landing_refusals()` reads `before`. In each case the run sees `current`, not `pulled`, and compares nothing. The window existed before 685, so this round didn't open it. The sturdier fix gives the local path what the pull-request path already has: `--check` prints `_commands_key()` of its plans, the run takes it back in `--approved`, and the run refuses when `_commands(c.deploy/c.wipe)` hashes differently. That covers every way the base can move, not only this close's own pull.

## Notes

**What I reviewed.** Only patch round 1: `git diff a991c792…` on `scripts/closing.py` (`_landing_refusals()` and the new `_commands_changed()`), `docs/REFERENCE.md` and `tests/test_base_pull.py`, against D4 in `decisions.md`.

**Trust boundary.** The remote's base branch is the untrusted input here. Its `.sdlc/config.toml` sets two host commands that close runs through `sh`: `land_deploy` and `close_cleanup`, the latter with `close_cleanup_runs`. Before this round a pull could change either after the person said yes (Tampering / Elevation: a command runs that nobody approved). D4 has the run refuse instead.

**D4 is done as decided.**
- **Same functions.** `_commands_changed()` builds the plans with `_deploy_plan()`, `_cleanup_plan()` and `_commands()`, which `_close_preview()` also uses. "Before" comes from `_config_at(before)`. "After" comes from `_config_at(refs/heads/<trunk>)`, which is the same commit `_close_preview()` then writes as the start ref and reads `c.deploy` and `c.wipe` from. So what the refusal compares is what the run would execute.
- **Cleanup switching on.** A cleanup whose `close_cleanup_runs` goes from false to true counts as a change, because `_commands()` gives None for a cleanup that doesn't run.
- **Unparseable pulled config.** If the pulled config won't parse, `_config_at()` returns None. Both plans then fall back to `c.cfg` with `because`, so neither runs. That fails safe: nothing unapproved executes.
- **Lands nothing.** The refusal returns before every other refusal and before the merge, so nothing lands. The base stays pulled, so the next `--check` names the new command and the run after it lands. The test covers both steps.
- **Refusal text.** It quotes both commands with `!r`. Those strings are already host config shown in close's question, so printing them exposes nothing new.

**Ran.** `pytest tests/test_base_pull.py -k changes_a_command` with xdist off (`SDLC_CPUS=1`): 2 passed. `build/patch-1.gate.md` shows the round gate green (`Scope: round`, exit 0). I didn't run the gate itself.

**Info.**
- **Own repo only.** A close of the plugin's own repo hands off to the merged `sdlc.py` (`_handoff()`). After a pull, that merged code includes whatever the remote's base brought in. That is the base branch's own code, as trusted as the base itself, and the round didn't change it.
- **Same-user races.** The race between reading `before`, the pull, and `_close_preview()` reading the tip needs a local process running as the same user. It is covered by the PREEXISTING line above.

- NIT: scripts/closing.py:1647: `_commands_changed()`'s docstring cites "D4", a decision id from this change's ledger, which close removes when the change lands. A later reader can't look it up. Cite 685 instead, as the neighbouring docstrings do. {docs S low}
