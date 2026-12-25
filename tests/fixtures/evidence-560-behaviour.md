VERDICT: PASS

I ran `command-run` on three Bash-shaped calls. Each one's output and exit came through, and the log noted all three. The `checks.md` check should pass. I did not test a full pool, so I did not see a read run unheld while every slot was taken.

## Notes
- **Gate:** `build/round-1.gate.md` shows attempt 1 FAIL and attempt 2 PASS (`Scope: round`, overall `GATE: PASS`). I did not rerun the gate or the suite.
- **`## The docs say what a slot-free read is`:** I expect it to pass. `slot-free` appears in `plugins/factory/README.md` (5 times), `MACHINE.md` (2), `docs/REFERENCE.md` (4) and `docs/FEATURES.md` (1), and the check runs `grep -q` on all four.
- **Not run:** I did not test a held command with a slot free, or a wait that exits 75. The gate's tests in `tests/test_machine.py` cover those.
- **Slot state:** the slot was free in each run, so these runs show output, exit and logging only. They do not show that a read skips the queue.
- **Outside the checkout:** `cat /etc/hosts | head -1` names a path outside the checkout, so it should hold a slot. It ran because a slot was free.

## Evidence
- `$ uv run --quiet --script plugins/factory/scripts/factory.py command-run --root $D --change 560 --log $D/log -- "eval 'cat a.txt' < /dev/null && pwd -P >| $D/cwd"`
  - It printed `hi` and exited 0.
- `$ uv run --quiet --script plugins/factory/scripts/factory.py command-run --root $D --change 560 --log $D/log -- "eval 'cat a.txt | wc -c' < /dev/null && pwd -P >| $D/cwd"`
  - It printed `3` and exited 0.
- `$ uv run --quiet --script plugins/factory/scripts/factory.py command-run --root $D --change 560 --log $D/log -- "eval 'cat /etc/hosts | head -1' < /dev/null && pwd -P >| $D/cwd"`
  - It printed `##` and exited 0.
- `$ wc -l $D/log`
  - It showed 3 lines, one per call.
- `$ grep -c slot-free plugins/factory/README.md plugins/factory/MACHINE.md docs/REFERENCE.md docs/FEATURES.md`
  - It showed 5, 2, 4 and 1.
