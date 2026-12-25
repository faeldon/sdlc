VERDICT: PASS

- FINDING: The change touches the sensitive paths `check.sh` and `tests/remote_gate.py`. It also edits this repo's `.sdlc/config.toml`. Nothing I read contradicts the spec.

## Notes
- **"This repo's round gate runs remote first" (R15):** I expect it to pass. `.sdlc/config.toml` has the exact lines `round_check = "./check.sh --round"` and `round_remote = "./check.sh --round --remote"`. The wrapped comment line begins `# \`round_check\` here, on a gate's share`, which the `grep -F` finds.
- **"The docs name round_remote" (R16):** I expect it to pass. `docs/REFERENCE.md` has a line starting `round_remote = `. All four docs contain `round_remote`, `75` and `gate's share` once the whitespace is collapsed. REFERENCE.md also has the phrase "round's `[commands] round_remote` with an agent's share".
- I ran no check from `checks.md` and no gate. I read the gate record `build/land-1.gate.md`: `Verdict: PASS`, `./check.sh`, exit 0.
- I did not run the remote path against a real GitHub mirror. That needs `gate.mirror`, and `remote-gate-setup-pending` still lists the live check as owed.

## Evidence
- I read the intent and `checks.md`. I read `build/land-1.md` and the gate record, and I read the diff for `factory.py`, `check.sh`, `tests/remote_gate.py` and `.sdlc/config.toml`.
- **Spec path (R2, R4, R5):** `_gate_step` now reads `round_remote` only at round scope. It runs that command on one agent slot (`step: remote-gate`) through `_held_run`. When the exit is 75 and the tree is unchanged, it runs `round_check` on a gate's share. It records one attempt with summed seconds and waits, both outputs joined, and the deciding run's exit. A host with no `round_remote` takes the old single-gate path, sized as before.
- **`check.sh` and `tests/remote_gate.py`:** on 75, `check.sh` now exits 75 and no longer runs the local gate itself. That matches the spec's R12: by hand it prints "The round gate to run here: ./check.sh --round".
- **Command run:** `uv run --group dev pytest -q tests/test_factory_gate.py tests/test_remote_gate.py tests/test_round_gate.py -n 2`. Result: 249 passed in 63s. I used 2 workers, within my share of cores.
- **Check inputs:** I grepped the same `config.toml` and doc strings that R15 and R16 test, as one-off reads. All were present.
