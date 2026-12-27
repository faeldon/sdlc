VERDICT: PASS

I found no failures. The one `checks.md` section should pass.

## Notes
- **`## Autopilot's checks are said to run after --begin`:** I expect it to pass. I ran the same four greps by hand, which the checks.md rule allows, and none of the old-order phrases remain.
  - `docs/REFERENCE.md` and `factory.py` hold neither `autopilot's, before its train` nor `and autopilot before its`.
  - `REFERENCE.md` holds `autopilot's, after its train begins`.
  - The factory README holds `is checks still due before the commit`.
  - The section's command chain therefore exits 0.
- **`decisions.md`:** D1 is the builder's default (`moved_undo` on every eject). It is not a blocking question. I found nothing that contradicts it.
- **Not run:** a live autopilot run on a host. It is paid, and the spec's Verification keeps it for the person.

## Evidence
- **Gate record:** `build/round-1.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, Scope: round, exit 0). I did not run the gate again.
- **New tests:** I ran the spec's Verification subset of `tests/test_autopilot.py` and `tests/test_train.py` with `-n 2`. All 42 passed. The subset covers the post-begin accept order, the far-behind pass, the failing and timed-out eject, a refused eject ending in `train --stop`, the eject's fault, the brought-up undo, a train whose every change left, the begin refusal's way on, and the out-of-time and current-`PASS` cases.
- **`autopilot.py` diff, against the spec:**
  - `land_batch()` has no pre-train accept loop. It holds a timed-out record first, then runs `land-check` and `--begin`.
  - `accept_checks()` runs `accept` once for each change in `--begin`'s `accept` list that is in the batch, in that order, each in its own worktree.
  - A change that fails or times out is held in the existing words (`CHECKS_TIMED_OUT` or the new `CHECKS_FAILED`). Each is then ejected with `TRAIN_COMMANDS["eject"]`.
  - A refused eject holds that change as `train --eject <num>: <why>`. The caller runs `train --stop` and holds the rest of the batch as `the train stopped at …`.
  - `train_ran()` now uses `setdefault`, so a hold already given keeps its words.
