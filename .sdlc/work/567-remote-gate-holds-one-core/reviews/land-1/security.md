I've read the code and the landing record. My verdict is below.

VERDICT: PASS

## Notes

This landing round opens no new trust boundary. The only real change from round 1 is that the conflict resolution moved the single inline gate run into `_held_run()`. That move keeps how the gate decides a verdict, how it runs and how a change could get past it. I checked these points in the merged code:

- **Where the gate commands come from.** `round_remote`, like `round_check`, is read only from the base branch through `_base_command(root, base, …)`, and only when the scope is `round`. A change can't turn its own gate remote, or point it at another command. `gate --land`, `land_rest`, `bisect_check` and `factory.py check` never reach it.
- **Running the commands.** Both runs go through `_run_check()`, with `child_env()` and the same `ROUND_ENV`. Neither uses `shell=True` outside `_sh()`.
- **Faking a pass.** A run is PASS only when the deciding run exits 0 and neither run changed the tree. A remote 75 that changed the tree never falls back: the gate records it as FAIL under the remote's `Command:`. Each run's before and after hashes are joined into the changed list, so an edit made during the remote run survives the fallback.
- **A remote 75 can't park a change.** `busy_of()` reads only the last run's output. A remote 75 is only the last run when it changed the tree, and `if busy and not changed` stops that from parking.
- **Reuse at landing (`train.reusable_gate`).** The `- {None}` removes an unset key from the set, so an empty `round_remote` never matches a missing `Command:`. The `Command:` line is the factory's own and sits in a vouched record.
- **What the record shows.** The helper still redacts the remote's output, and nothing new names the mirror. `GH_HOST=github.com` and `--hostname github.com` on each `gh api` call are real hardening. The private-repo check now always asks the server the push goes to.
- **Destructive operations.** None added. The helper pushes only under `refs/gates/<login>/` and deletes that ref in `finally`.
- **Dependencies and secrets.** No new dependency, and no secret in the code, tests or the change's records.

**Medium: an edit between the two runs isn't seen.** In `plugins/factory/scripts/factory.py`'s `_gate_step()`, a fallback's attempt records `Worktree:` and `Untracked:` from `runs[0]`. That is the tree taken before the remote run. But `round_check` runs on whatever the worktree holds when its gate share comes free, after waiting up to `SLOT_WAIT`. The hashes are taken around each run on its own, so a file written during that wait shows up in neither run's changed list. The record could then show PASS for a tree that `round_check` never tested.

- **Why Medium, not High:** it needs a local process writing to the worktree in that window, and the builder has finished by then. Only a train that sets `land_rest` reuses a round PASS (`reusable_gate`), and this repo sets none, so its landing always runs `check` in full.
- **Fix:** take `ran_on` and `unseen` from `runs[-1]`, the run that decides the attempt (a remote 75 tested nothing). Or fail the attempt when `runs[1]`'s `ran_on` differs from `runs[0]`'s.

**Info: older worktrees.** A worktree that branched before this lands still has the old `check.sh`, which falls back to the local suite inside the one agent slot. Once the base names `round_remote`, that suite runs on `SDLC_CPUS=1`. It's slow, not exploitable, and goes away after `fresh` or a rebase.

- NIT: plugins/factory/scripts/factory.py:7139: a fallback's `Worktree:` is taken before the remote run, not before the run that decided the attempt. Take `ran_on`/`unseen` from `runs[-1]` so the record names the tree that was tested {robustness S med}

**Done well:** the hashes are taken around each run on its own, and a remote run that changed the tree never falls back. Together those close the most likely way for a two-run gate to hide an edit. The resolution's switch to `_untracked_count(root) or 0` gives the same count as before, since the conditional groups as `0 if land else (_untracked_count(root) or 0)`.

**What I read and ran:**
- I read the intent, the spec, `decisions.md` (D1–D3 are settled), `build/land-1.md`, my round-1 security review, and the land gate record. The land gate was a PASS on `./check.sh`: exit 0, 738.7 s, tree unchanged.
- I read the whole diff from `9981ac1f`: `factory.py` (`_held_run`, the `_gate_step` gate block and its output), `train.py`, `check.sh`, `tests/remote_gate.py`, `scripts/sdlc.py`, `.sdlc/config.toml` and the build skill.
- I read `worktree_tree`, `_landing_hashes` and `_untracked_count` to confirm the gap above.
- I ran no tests; I didn't need to for this verdict.
