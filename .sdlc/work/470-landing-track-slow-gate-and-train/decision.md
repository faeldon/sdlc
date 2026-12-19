DECISION: READY

**Why:** All seven reviewers in round 1 returned `VERDICT: PASS`, and the round's gate (`./check.sh --round`) is green. The three requirements the build report names are built and tested. They are the `build` landing step with the `slow gate` label, the lower train changes recording the tip's step, and the bisect prefix. Four minor nits (F1–F4) are all dispositioned `minor` in `findings.md`, and none would stop a later run. There is no `notes.md` or `decisions.md`, so no defaults or decisions are open.

**Open items:** none.

**Decisions to confirm:** none.

- SHOWN: `gate --land` and `--build` now write `land-step.md` for every live stacked change below the gated one, so a train of three shows all three cards at the gate. The change gates the whole train at the tip, and a bisect gates only its prefix. — This is the board behaviour the intent asked for.
- SHOWN: The build kept `test_a_green_train_of_three_gates_once` within its git-call bound by using the train state's `worktree` and writing each lower change's record from the gating checkout. It also dropped the `_rebasing()` check. — This departs from the plan's first design, and `plan.md` records it under *As built*.
- SHOWN: `recheck` and `review` are not copied to the lower changes. The intent's open question is settled this way. — It is a deliberate limit on scope.

**For the person at ship:** Look first at `landing.py: train_gating()` and the `_gate_step()` call to it in `factory.py`. Then check that `LAND_STEPS` in `factory.py` matches its pinned copy in `scripts/factory_records.py`, and that `LAND_AT`, `LAND_LABEL` and `LAND_TIMES_STEPS` in `board.py` agree with both. The change touches no published interface beyond the one new landing step value, `build`, which the intent states. The intent's Outcome, which the person approved, names that step.

- IMPACT: patch — The board and records now show the slow gate and the lower train changes accurately. Nothing a holder of the previous release must do changes, and an older record without `build` still reads.

There are no unticked `- [ ]` items, so no `- UNDONE:` lines apply. F1–F4 are `minor`, dispositioned in `findings.md`, and were not carried to `notes.md`.
