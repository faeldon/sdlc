VERDICT: PASS

## Notes

I read each `checks.md` section against the files as they stand and ran none of them. I expect all three to pass.

- **The base names the pull-request gate:** I expect a pass. `.sdlc/config.toml` has `pr_checks = ["linux", "windows"]` and the exact `pr_rest = "claude plugin validate --strict . && ..."` line once each. `sdlc.py config` resolves both keys and reports `"warnings": []`.
- **The skip decision gets the deep review:** I expect a pass. `"tests/ci_skip.py",` sits at line 77 of the `sensitive` list, next to `"tests/remote_gate.py",` at line 76.
- **The docs name the pull-request gate:** I expect a pass. I compared the diff text with each whitespace-tolerant pattern, and all seven match.
  - `.sdlc/SDLC.md` says "A landing through a pull request is gated by CI's `linux` and `windows`…" and "the `pr_rest`, with no run on the mirror".
  - It also says "A direct landing's gate is the whole suite".
  - `docs/CONTRIBUTING.md` has "It skips its suite on a push to `main` that GitHub's merge of a tested pull request…" and "Every other push runs it".
  - `.sdlc/config.toml` has "# A direct landing's gate, tried first on the mirror".

**Not exercised:** the skip path itself, the `scope` job on a real push to `main`. The branch where the script reads GitHub could not run on this Mac. The `decide()` unit tests cover it.

**Not a change request:** `ci_skip.py` imports `tomllib` at the top, so it crashes on Python older than 3.11. CI's Ubuntu runner has 3.12. Under `continue-on-error` a crash leaves the output unset, so the suite would run.

## Evidence

- **Gate record:** `build/round-1.gate.md` reads `GATE: PASS` (round scope, exit 0). I did not rerun the gate.
- **Config:** `sdlc.py config` shows `pr_rest`, `pr_checks` and `land_remote`, with no warnings.
- **Targeted tests:** `pytest tests/test_ci.py tests/test_base_ci.py` gave 50 passed.
- **Off the base branch:** I ran `python3 tests/ci_skip.py` with a push to `refs/heads/x`. It printed `skip=false: not a push to the base branch (push refs/heads/x)`, exited 0, and wrote one `skip=false` line to `GITHUB_OUTPUT`. This matches R6 and R8.
- **Base-branch push with no `tomllib`:** I ran it with a push to `main` under `/usr/bin` Python, which is 3.9 here. It crashed with `ModuleNotFoundError: tomllib` and exit 1, and wrote no output line. That is the case described above.
- **Workflow:** `check.yml` has the `scope` job. Both `linux` and `windows` have `needs: scope` and the R4 `if:` expression exactly as specified.
- **Docs:** the diffs of `SDLC.md`, `CONTRIBUTING.md` and the config comment match R11.
