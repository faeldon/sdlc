VERDICT: PASS

No Critical or Required findings. The change kept from last round, the `fresh` sentence in `plugins/factory/README.md`, was made. It now says `fresh` leaves the branch where it is, `held` or refused, and `cmd_fresh()` does that: both `held` returns come before `train_refusal()`, which in turn comes before `fresh_branch()`. The docstring says the same.

## Notes

- NIT: scripts/sdlc.py:6283: `cmd_ship()` refuses with a literal `_stage(path) == "dropped"`, although the table already declares which stages `ship` moves from. A stage added without a `ship` row would still be stamped here. The R14 moves test would catch that, so it only matters for keeping the table as the one place the rule is written. {refactor S low}

**Done well:** `test_fresh_never_moves_the_branch_of_a_change_live_in_a_train` runs every declared member state and no train at all. It checks that the branch head doesn't move on a refusal and reaches the base tip otherwise, so it would fail if the guard were missing or ran after the branch had moved.

**What I ran:** `uv run --group dev pytest -q -n 2 tests/test_train_lifecycle.py -k "fresh or no_build_starts"`, which reported 7 passed. The round 3 gate record shows PASS (`./check.sh --round`, scope round). I didn't run the gate or any `checks.md` section.
