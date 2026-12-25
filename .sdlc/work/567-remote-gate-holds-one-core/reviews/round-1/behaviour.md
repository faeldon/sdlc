VERDICT: PASS

The remote round gate holds one agent slot, and the local fallback holds a gate's share. The change's own tests pass, and I expect both acceptance checks to pass.

## Notes
- **`checks.md`, *This repo's round gate runs remote first* (R15):** I expect it to pass. `.sdlc/config.toml` has `round_check = "./check.sh --round"` on its own line. It also has `round_remote = "./check.sh --round --remote"`, and the comment containing "`round_check` here, on a gate's share". I ran the grep tests those lines use by hand, and they matched.
- **`checks.md`, *The docs name round_remote* (R16):** I expect it to pass. `docs/REFERENCE.md` has a line starting `round_remote = `. The four docs each contain `round_remote`, `75` and "gate's share" once whitespace is collapsed. REFERENCE.md also has the "round's `[commands] round_remote` with an agent's share" wording. I ran the same greps by hand and none reported a missing token.
- **Decisions D1 and D2:** these are the builder's findings and are not answered. Until this change lands, its own gates read the base branch's config, which has no `round_remote`. They run this worktree's `check.sh`, which now hands 75 back. If the mirror can't run during these rounds, the gate records a red attempt with `Exit: 75` instead of falling back. That is expected and goes away at landing.
- **Not run:** I did not run the whole suite or the gate. The round-1 gate record shows PASS for `./check.sh --round --remote` in 743 seconds, with the worktree and changed hashes recorded.

## Evidence
- I ran the named tests with `-n 1`, since `SDLC_CPUS=1`. `tests/test_factory_gate.py`, `tests/test_remote_gate.py` and `tests/test_round_gate.py`, selected with `-k "remote or fallback"`, gave 59 passed. These tests cover the spec's R2–R9, R12–R14 and R10's non-remote paths.
- `test_a_remote_round_pass_is_reusable` (R11) and `test_round_remote_is_a_commands_key` (R1) gave 2 passed.
- My first doc-check command exited 75, because the machine's slots stayed short for about 300 seconds and the command never ran. I reran it once and it completed.
- In `check.sh`, `--round --remote` runs `tests/remote_gate.py run`. A comment there says that on exit 75 nothing else runs and 75 is handed back for the factory to run `./check.sh --round` (R12).
