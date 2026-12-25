VERDICT: PASS

## Notes

I read each `checks.md` section and did not run any of them.

- **gate.yml is the base branch's:** I expect it to pass. `git diff HEAD -- .github/workflows/gate.yml` is clean. The check itself diffs against `$SDLC_BASE`, so that is an approximation, but the change doesn't touch the file.
- **This repo's landing gates run remote first:** I expect it to pass.
  - `.sdlc/config.toml` has both exact key lines.
  - The comments, with whitespace squeezed, contain "holding one agent slot", "on its 75, \`check\` here", "on its 75, \`bisect_check\` here" and "nothing runs the whole suite on macOS before a change lands".
  - The old "every landing runs \`check\`" sentence is gone (0 matches).
- **The docs say where a landing gate runs:** I expect it to pass.
  - All eight files contain `land_remote`, `bisect_remote`, `Remote:` and `75`. My loop found no missing term.
  - `CONTRIBUTING.md` and `SDLC.md` each carry the macOS sentence.
  - "nothing lands gated on Linux alone" is gone from `SDLC.md`.
  - *Checks only a person runs* names `./check.sh --remote` and `./check.sh --failed --remote`.
  - The old "every landing's \`./check.sh\` and a bisect's" wording is gone from `CONTRIBUTING.md`.
- **Not run:** a live remote gate against the real mirror. It needs the person's mirror, and the spec lists it under Verification.
- **Not run:** the gate (`./check.sh`, the whole suite). The record at `build/round-1.gate.md` shows `GATE: PASS` for attempts 1 and 2.
- **Uncommitted tree:** the change sits uncommitted in the worktree (24 modified files plus the work folder). I reviewed that working tree.

## Evidence

All commands ran in the foreground.

- **Remote and round-gate tests:** `pytest -n $SDLC_CPUS tests/test_remote_gate.py tests/test_round_gate.py -k "remote or failed or full"` gave 84 passed. These cover R10 to R12: the helper's `--full` and `--failed` modes, the `check.sh` forms, and the `SDLC_FAILED_IDS` handling.
- **Factory, train, retro and land tests:** the same flags on `tests/test_factory_gate.py`, `tests/test_train.py`, `tests/test_retro.py` and `tests/test_land.py` with `-k remote` gave 52 passed. These cover R2 to R9: the agent-slot hold, deciding on the remote's own exit, the 75 fallback, bisect handling, `gate=full`, and the retro's third figure.
- **End-to-end path on `check.sh`:** the spec describes this path through `./check.sh --remote` and `./check.sh --failed --remote`. Running them would need a real mirror, so I ran the closest path, `./check.sh --remote --round`. It exited 2 and printed `usage: ./check.sh [--round [--remote] | --remote | --rest | --failed [--remote]]`. That refuses the combination before any step runs and names both new forms, as R10 asks.
- **`gate.yml`:** `git diff --quiet HEAD -- .github/workflows/gate.yml` exited 0, so the file is unchanged (R13).
