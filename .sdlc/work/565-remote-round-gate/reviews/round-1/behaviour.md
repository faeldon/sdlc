VERDICT: PASS

I ran the end-to-end path as far as it can run here. This clone has no `gate.mirror` set, so the remote half (push, dispatch, poll) was not run. The spec puts that in the person's own Verification steps.

## Notes
Each check in `checks.md`, read and not run:
- **R18, round gate runs remote:** I expect it to pass. `.sdlc/config.toml` has `round_check = "./check.sh --round --remote"`, no `land_rest` line, and a comment naming `tests/remote_gate.py`.
- **R19, docs say where the gate runs:** I expect it to pass.
  - `gate.mirror` and `--remote` appear in both `docs/CONTRIBUTING.md` and `.sdlc/SDLC.md`.
  - The `### The round gate off this machine` heading is there.
  - The `./check.sh --round --remote ` line, "Protect the mirror's" and "never skips" are all in the contributing doc.
  - `gate.mirror` appears under *Checks only a person runs* in `SDLC.md`.
  - This clone has no mirror set, so the no-leak part passes trivially.
- **R20, design philosophy opens on the Principles:** I expect it to pass. The section's opening lines point at `.sdlc/PRODUCT.md`.
- **R21, nothing in the plugin changes:** I expect it to pass. `git diff --name-only HEAD` over the plugin paths printed nothing. The changed files are only `.sdlc/SDLC.md`, `.sdlc/config.toml`, `check.sh`, `docs/CONTRIBUTING.md`, `tests/` files, and the new `gate.yml`, which is not `check.yml`.

I did not run `checks.md` itself. The one diff command was my own read of the R21 paths.

Not run: the real remote path. It needs a configured private mirror, a signed-in `gh` and runner minutes. I also did not run `check.sh --round --remote` end to end, because its fallback would run the whole local round gate, which the gate record already covers.

## Evidence
- **Gate record:** `build/round-1.gate.md` says PASS, command `./check.sh --round`, exit 0, tree unchanged. I did not run the gate again.
- **Helper with no mirror:** `uv run … python tests/remote_gate.py run` exited 75 with one line saying no gate mirror is set and naming `git config gate.mirror <owner>/<name>`. `git status --porcelain=v1 -uall` was identical before and after (R3 and R4 hold on this path).
- **`check.sh` usage:** `./check.sh --remote`, `--rest --remote` and `--remote --round` each exited 2 with `usage: ./check.sh [--round [--remote] | --rest]` (R1).
- **`gate.yml`:** dispatch only, `permissions: contents: read`, `run-name: gate ${{ inputs.id }}`, a four-shard matrix with `fail-fast: false`, `timeout-minutes: 15`, inputs reaching steps only through `env:`, actions pinned by commit, and steps named `ruff check`, `ruff format --check` and `pytest` (R16).
- **Tests:** `tests/test_remote_gate.py` gave 33 passed (about 2 min 17 s), with `-n` set to my `SDLC_CPUS` share. It covers R3–R16, including signals and stale-ref sweeping, verdicts, budget and redaction, offline against stand-in `gh` and a bare mirror.
