VERDICT: PASS

The spec's three paths behave as it says. The bad cost byte, the idle train card and the upgraded run's next step each read correctly in the tests, and I ran the cost reader by hand.

## Notes
- **Bad byte in a cost file:** `cost()` read a file with one good line and one undecodable line. It returned usd 1.0, runs 1 and unknown 1, with no exception. `run_cost()` makes the same change (`read_bytes()`). I did not run the factory's copy by hand. The build's test covers it and checks that the two readers agree.
- **Train with no loop running:** `test_a_train_with_no_loop_running_needs_you` passes, at `test` and at `shipped`.
  - With the lock free, the card is under Needs you, on the board and in `status`.
  - With the lock held, it stays under Landing and is marked unattended.
  - A stop the loop recorded reads as before.
  - `status` tries the lock once per reading, and only when it meets such a change.
- **Upgraded run's next step:** `test_an_upgraded_run_at_plan_names_the_factory_build` passes. A Tier 2 run at `plan` with an upgrade file now names `/sdlc-factory:build NNN`. Before the upgrade file exists it still says `/sdlc:spec`.
- **Gate:** The gate record for this round is `build/round-1.gate.md`, `GATE: PASS` with `./check.sh` exit 0. I did not rerun the suite.
- **`checks.md`:** The change has none (Tier 1), so there is nothing to read.
- **Departure from the Approach:** The build reads the cost file as bytes where the Approach said `errors="replace"`. The builder's reason is that `errors="replace"` could leave a bad line parseable. This meets the Outcome, since an undecodable line counts as unknown.
- **Uncommitted:** The work is uncommitted in the worktree. That is not a failure here.

## Evidence
$ uv run --group dev pytest -q tests/test_board.py -k "no_loop_running or upgraded_run_at_plan or byte_that_wont_decode or train_of_three" -p no:cacheprovider
$ D=$(mktemp -d) && mkdir -p $D && printf '{"session":"a","cost_usd":1}\n\xff\xfe bad\n' > $D/costs.jsonl && mkdir -p $D/runs && mv $D/costs.jsonl $D/runs/costs.jsonl && uv run --group dev python -I -c "
import sys,importlib.util
from pathlib import Path
s=importlib.util.spec_from_file_location('fr','scripts/factory_records.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
print(m.cost(Path(sys.argv[1])))
" $D
