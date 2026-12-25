VERDICT: PASS

## Notes

- **checks.md, "The pull-request refusal is retired" (R1):** I expect it to pass. `git grep` for `pr_mode_refusal|PR_MODE` in `plugins/factory/` and `tests/test_land.py` found nothing, so the negated grep exits 0.
- **checks.md, "The docs say the factory proposes through pull requests" (R22):** I expect it to pass. I did not run the check. I ran each of its grep conditions one at a time, and all of them held:
  - The retired sentences are gone.
  - The new phrases are in REFERENCE.md, AGENTS.md, the factory README and the autopilot skill.
  - `pr.md`, `resume.md` and the land `SKILL.md` carry their `wait` and `pr.md` lines.
- **Gate:** I did not rerun it. `build/round-1.gate.md` records PASS for attempts 1 and 2 under `./check.sh --round --remote`.
- **Not run:** I did not run the other tests the spec names (`tests/test_land.py`, `tests/test_train.py`, `tests/test_autopilot.py`, `tests/test_train_lifecycle.py`). The gate record is where their result sits.

## Evidence

- **End-to-end path:** I ran `tests/test_land_pr.py`, the spec's own offline end-to-end file. It drives a bare remote and a fake `gh`, so it never reaches GitHub. All 24 tests passed in 95s, run with `-n` set to `SDLC_CPUS` (2 if unset).
- **What those tests cover:** the spec's R2 to R21 checks, including:
  - One pull request open at a time.
  - Nothing proposed before the gate.
  - The `wait` loop and its stop.
  - Resuming after a kill.
  - Autopilot building on while a proposal waits.
  - A repo switching to pull requests partway through a train.
  - A local train still running close alone.
- **Doc greps:** the `git grep` and `grep -F` conditions copied from `checks.md` all returned the expected results, as listed in Notes above.
