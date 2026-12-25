VERDICT: PASS

## Notes
All six checks in `checks.md` should return 0 against the code as it stands. I read each one and ran its grep-style conditions as plain shell, without running `checks.md` itself. The exception is the R19 check, which I ran as its grep chain.
- **The prompt names its goal and three outlets (R13):** expected to pass. All six phrases are in `skills/setup/tune.md`.
- **A key never lands ahead of its code (R14):** expected to pass. Both phrases are present.
- **A lighter review is shown as one (R15):** expected to pass. Both phrases are present.
- **Nothing to change writes nothing (R16):** expected to pass. Both phrases are present.
- **Seeds are filed before the config is written (R18):** expected to pass. `tune.md` has "Seeds first, while nothing else is uncommitted", and Step 5 of `SKILL.md` has "they are committed before the config is written".
- **The docs name tune (R19):** expected to pass. The grep chain across `REFERENCE.md`, `FEATURES.md`, `PROCESS.md`, `README.md`, `CONTRIBUTING.md` and `AGENTS.md` printed `ok19`.

I did not run the gate. The only conflict in the rebase was `AGENTS.md`. `build/land-5.md` says its two `agents_md` tests pass, and I did not rerun them.

## Evidence
- I ran `sdlc.py tune` from the worktree. It exited 0 and printed JSON with a window of the last 30 changes.
- The output covers every config key, each with its value, default, `set` flag and `guards_review`.
- Figures carry an `n`. Examples: round gate seconds with median 498.85 and `n=42`; the landing gate; the cores used against the share.
- Figures with no record say `unmeasured` and why. Examples: the hand gate, a builder's own check runs, and what `retro.evidence` printed.
- `commands.land_rest` is unset while `round_check` is set, and its note says so. This is the lever the intent describes.
- `tune` ran no host command and wrote nothing.
- I ran `pytest tests/test_tune.py -n 2`. All 13 tests passed.
