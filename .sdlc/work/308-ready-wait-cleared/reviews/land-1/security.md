VERDICT: PASS

## Notes

This is my first time on this landing round, so I reviewed the whole diff from `c4dd1542`. The rebase only merged entries into lists. Since rounds 1–6, it added no new code that handles untrusted input.

- **Unattended command execution (new `precheck`):** this is the main thing the change opens up. The build loop, and autopilot through `AUTOPILOT_STEPS`, now runs commands from the agent-written `checks.md` before `stage: test`. Three things limit it:
  - It is gated by `read_only_command()` on every check. That is autopilot's existing bar, and the person confirmed it in D1.
  - The build's yes question now says it will happen (`run_clauses()`).
  - `accept` still has no rule in the build skill.

  A check that isn't read-only is held, not run. The held reason is squeezed onto one line (`" ".join(held.split())`), so a crafted command can't inject a fake `Verdict:` or `By: precheck` line into `build/land-accept.md`. The file is vouched anyway.
- **Stale-pass tampering:** `accept_build()` hashes the diff and `checks.md`, and gives the same result at `stage: build` and `stage: test`. Editing code or `checks.md` after `precheck` therefore makes its `PASS` stale. The checks then show unpassed and `land-check` raises its signal again. The round-5 change kept for the refused-commit path is still in place, and `test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed` passes.
- **Auto-landing loosened by D3 and D4:** a batch whose checks passed on the build as it stands can now approve itself. The person decided both, so I'm not raising it again. The train still runs the checks again at the tip as stacked.
- **Train log and ready-waits (metrics only):** these are read from the git common dir and the branch, parsed as JSON rows, and malformed or out-of-order rows are skipped. Close's whole lead line is wrapped in `try/except` and reports `lead=failed`. Only whole minutes reach the trailer: no paths, names or text. A forged log row could only skew a retrospective share.
- **Landing conflicts** (`HELP_ORDER`, `RECORD_NAMES`, `RECORD_FILES`): these are union merges only. I confirmed `"precheck"` is in `HELP_ORDER` next to main's `"urgent"`.
- **What I checked and ran:**
  - Read `build/land-1.gate.md`: `GATE: PASS`, `./check.sh`, exit 0.
  - Read `build/land-1.md`, `conflicts.md`, `decisions.md`, and the round 5 and 6 security reviews.
  - Read the diff of `landing.py`, `factory.py`, `run_state.py`, `autopilot.py`, `closing.py`, `factory_records.py`, `metrics.py`, `retro.py` and both skills.
  - Ran `pytest tests/test_land.py tests/test_modules.py -k "precheck or refused_commit or passed or record_names or train_log"`: 23 passed.
