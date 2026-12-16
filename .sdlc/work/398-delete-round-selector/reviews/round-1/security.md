VERDICT: PASS

## Notes

No security problems found. This change only removes a narrowing of the gate, so after it lands every factory build round runs the whole `./check.sh`. Nothing loosens a control.

**Trust boundaries the diff touches.** There is one: the command a round's gate runs, and which files get the deep review.
- **The gate command.** `factory.py` takes `round_check` from the base branch's config, not from the change's own. A change can't use its own `.sdlc/config.toml` to put back a narrower gate. Once this lands the base names no `round_check`, so `_round_command()` falls back to `check`. That holds for every change still open, because each reads the base as it is then.
- **`round-check.sh` leaving `[review] sensitive`.** While the base still names `round-check.sh`, it also still lists it as sensitive. So this change, and any other built before it lands, gets the deep review if it edits that file, and a change can't drop the file from its own list. After this lands, no gate runs `round-check.sh`, so editing it can't touch any gate. Taking it off the list is safe.
- **Tampering with `round-check.sh` under STRIDE.** The new script runs `cd "$(dirname "$0")"` and then `exec ./check.sh`, with `set -euo pipefail` and a quoted `dirname`. It reads no environment variable, so there's nothing to inject. The file is still mode 100755 (`ls -l`: `-rwxr-xr-x`).
- **Secrets and dependencies.** No secrets, no new dependencies, and no destructive operations. The new test reads only the repo's own `config.toml` through `tomllib`.

**Low / Info**
- The new `test_the_gate_itself_is_reviewed_in_depth` in `tests/test_factory_depth.py` pins `check.sh` on `[review] sensitive`. That keeps the guard the deleted `tests/test_round_tests.py` used to give.
- The two leftover mentions of `.sdlc/round-tests.py` are in `tests/test_evidence_record.py:1693,1713`. They are sample strings that the intent says must stay. They aren't an executed path.
- D1 in `decisions.md` is a builder finding about an environment-sensitive test in `tests/test_machine.py`. It is not a security issue and not mine to settle.

**What I checked.** I read:
- `intent.md` and `decisions.md`
- `git status` and `git diff` for each edited file
- the new `round-check.sh` and its mode
- the round-1 gate record: `GATE: PASS`, `Command: ./round-check.sh`, `Scope: round`, exit 0, 443.8 s
- a grep for any remaining reference to the deleted scripts in `.py`, `.sh`, `.toml` and `.yml` files

I didn't run the gate.
