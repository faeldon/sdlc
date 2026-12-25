Still reviewing: the shell kept timing out on machine slots, so I'm finishing from the code I've read.

VERDICT: PASS

## Notes

This change opens no new trust boundary. `round_remote` is read through `_base_command()` from the base branch alone, as `round_check` is. So a change can't switch its own gate's remote form on, or point it somewhere else. Both runs go through `_run_check()` with `child_env()` and `ROUND_ENV`, as before.

**STRIDE over what the diff touches**
- **Tampering (the gate record as proof):** the verdict is still `code == 0 and not changed`, using the deciding run's exit. A remote exit of 75 that changed the tree goes to FAIL and never falls back (`not runs[0]["changed"]`). Before and after hashes are taken around each run separately and the changed paths are joined, so an edit made during the remote run can't be lost when the fallback runs. Nothing about `Command:` or vouching changed: one attempt, vouched by the same `_vouch()` before it is written.
- **Spoofing (reuse at landing):** `train.reusable_gate()` now also accepts a round attempt whose `Command:` equals the base branch's current `round_remote`. That line is written by the factory and sits in a vouched record. The set subtraction `- {None}` stops an unset key from matching a missing command. This does not widen reuse to anything a change controls.
- **Elevation through parking:** a remote exit of 75 is never read as busy. `busy_of()` reads only the last run, and the only way a remote 75 ends up last is a changed tree, which `if busy and not changed` stops from parking. This holds even with `[park] exit = 75`.
- **Information disclosure:** the new couldn't-run line names only `./check.sh --round` and never the mirror. The remote's output is still redacted before it reaches the tail, and the fallback adds only local output. The record that gets committed (and is public at close) doesn't name the mirror.
- **R14 hardening:** adding `GH_HOST=github.com` to `Gate.env` and `--hostname github.com` to the three `gh api` calls is a real improvement. The privacy check (`repos/{mirror} .private`), the login read and the workflow-sha read now go to the host the push reaches. Before, a caller whose `gh` defaulted to another host could have had the private check answered by the wrong server.
- **Denial of service / resource use:** the spec's own edge case still applies, and it is about resources, not exploitable. A worktree branched before this lands still has the old `check.sh`, whose `--remote` falls back inline. Once the base names `round_remote`, that local round suite would run inside one agent slot with `SDLC_CPUS=1`, which is slow and could reach `GATE_TIMEOUT`. It goes away after `fresh` or a rebase. Info only.

**Destructive operations:** none added. The helper still pushes only under `refs/gates/<login>/` on the mirror and deletes that ref in `finally`. If the fallback's slot wait expires, the change parks and nothing is recorded; the remote's ref is already cleaned up by the helper.

**Secrets and dependencies:** no new dependency, and no secret in code, tests or artifacts.

**What I checked**
- The intent, the spec, `decisions.md` (D1 and D2 are open builder findings, not questions to me), and the diff of `factory.py`, `train.py`, `check.sh`, `tests/remote_gate.py`, `.sdlc/config.toml`, `scripts/sdlc.py` and the build skill.
- `_gate_step()` read in full around the change: the verdict, the busy and park paths, how the attempt is built, and the `why` in the output.
- The round-1 gate record: PASS on `./check.sh --round --remote`, exit 0, tree unchanged.
- I couldn't run any shell command: both tries exited 75 because the machine's slots stayed short. My verdict rests only on reading the code, which I could do, so this isn't marked UNRUN.

**Done well:** taking the before and after hashes around each run separately (R7), and refusing the fallback when the remote run changed the tree, closes the obvious way a two-run gate could hide an edit.

- NIT: plugins/factory/scripts/factory.py:6914: if `round_remote` is set but `_round_command()` sent the round back to `check`, nothing in the output says the remote was skipped. Only `why` says the round fell back. One phrase in `why` would make that easier to diagnose. {docs S low}
