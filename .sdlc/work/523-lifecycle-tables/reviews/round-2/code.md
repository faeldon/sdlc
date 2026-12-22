VERDICT: PASS

I found no Critical or Required findings. The three kept doc changes are all made:

- **`docs/PROCESS.md` and `docs/CONTRIBUTING.md`:** both now name which states are stored (a change's stage, a deploy's `deploying`, `stopped` or `waiting`, and a train member's `landed` or `ejected`).
- **`AGENTS.md`:** it now says that `mark-spec`, `write-spec` and `tell` still compare the stage themselves.

The rework to `factory.py` and the tests broke nothing I could find:

- **`fresh`:** it asks `train_refusal()` before `fresh_branch()`, so it can't move the branch of a change live in a train.
- **Tests:** the stage tests now include a change with no readable stage. The train test now checks that `train --begin` refuses while the loop's lock is still held.

## Notes

- NIT: scripts/sdlc.py:6283: `cmd_ship()` refuses with a literal `_stage(path) == "dropped"`, although the table already declares which stages `ship` moves from. A stage added without a `ship` row would still be stamped here. The R14 moves test would catch that, so it only matters for keeping the table as the one place the rule is written. {refactor S low}
- **`fresh` wording, no change needed for behaviour:**
  - The factory README says `fresh` refuses a change a train still has to land. A live change at `stage: test` that `start` would offer a patch round instead returns `held`, because that branch of `cmd_fresh()` returns before `train_refusal()` is asked. The branch doesn't move either way.
  - `test_fresh_never_moves_the_branch_of_a_change_live_in_a_train` builds its change at `stage: plan`, which a live member doesn't normally have. So it proves the guard is there, not that a train at `test` or `shipped` reaches it.
  - I read this from the code and ran no case for it.
- **Done well:** the new `fresh` test checks that the branch head stays put, not only the refusal message, and covers every member state.
- **Commands:**
  - I ran `git status`, `git diff`, `grep`, `sed` and `cat` over the code, tests and change folder.
  - I ran `uv run --group dev pytest -q tests/test_train_lifecycle.py -k fresh_never_moves -n "${SDLC_CPUS:-2}"`, and 4 passed.
  - My first read command exited 75 because the machine's slots were short; its retry ran.
  - `build/round-2.gate.md` shows PASS for `./check.sh --round`. It is a round-scoped check, so the landing still runs the whole suite.
