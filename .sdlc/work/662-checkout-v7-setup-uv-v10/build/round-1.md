I've bumped `actions/checkout` to v7.0.1 and `astral-sh/setup-uv` to v10.4.2 in both workflows, turned cache pruning back on, and added a test that catches the two workflows pinning one action to different commits. The full gate (`factory.py check 662`) passed; nothing is committed.

## Slices built

1. **The new test.** `split_pins()` in `tests/test_ci.py` reads every `uses:` line across the workflows and reports any action pinned to more than one commit. It reads quoted values as YAML does and skips local `./` actions. Two tests use it:
   - `test_two_pins_of_one_action_are_refused` feeds it made-up workflow text where checkout is split and setup-uv isn't, and expects only checkout reported.
   - `test_each_action_is_pinned_to_one_commit_across_the_workflows` holds the real workflows to the rule `gate.yml`'s comment states.

   Both went red first on the missing `split_pins` name.
2. **The bump.**
   - Both jobs in `check.yml` and the one in `gate.yml` now pin checkout to `3d3c42e5… # v7.0.1` and setup-uv to `36300bab… # v10.4.2`.
   - Each of the three setup-uv steps sets `prune-cache: true`; `gate.yml` keeps `enable-cache: true`, and its checkout keeps `persist-credentials: false` and the `ref` from the environment.
   - `STEP_NAMES` in `tests/test_remote_gate.py` now names the new SHAs.

## Proving the tests can fail

- **The rule that both workflows pin the same commit:** I bumped `check.yml` alone first, and the real-workflow test went red on its assertion (`assert {'actions/che... (gate.yml)'}} == {}`). It went green once `gate.yml` was bumped.
- **The helper itself:** I changed its "more than one commit" condition from `> 1` to `> 2`. The fixture test went red on its assertion (`assert {} == {'actions/che...(check.yml)'}}`), and I put the line back with Edit.
- **The pins and `prune-cache`:** these are lines only a revert could remove, so I proved them with two sections in `checks.md` rather than suite tests. One counts each new pin in each file and finds neither old SHA; the other counts `prune-cache: true` (two in `check.yml`, one in `gate.yml`). Both passed when I ran them by hand.

## The lists your docs restate

The diff changes no count or list the docs restate. `git grep` for `v4.4.0`, `v6.8.0` and `prune-cache` in `README.md` and `docs/` found nothing. The old SHA `11d5960a…` is left only as sample data inside `test_ci.py`'s existing pinning test, where any 40-character SHA would do.

- PERSON: after landing, copy the new `.github/workflows/gate.yml` to the gate mirror's `main`, James. Until then the remote round gate refuses the mirror's different copy and falls back to the local gate.
- UNTESTABLE: none

No decisions raised. I wrote no `SKIP REVIEW` line: the diff touches `.github/workflows/`, a sensitive path, so every reviewer runs.

## Evidence

- `uv run --group dev pytest -q tests/test_ci.py` (before `split_pins` existed): 2 failed on `NameError`, 3 passed.
- The same file with `split_pins` added: 5 passed.
- After bumping `check.yml` alone: 1 failed on the assertion above, 4 passed.
- `pytest -q tests/test_ci.py tests/test_remote_gate.py` after both workflows and `STEP_NAMES`: 144 passed.
- `pytest -q tests/test_ci.py::test_two_pins_of_one_action_are_refused` with `> 2`: failed with `AssertionError: assert {} == {...}`.
- The two `checks.md` blocks, run by hand under `sh -e`: exit 0.
- `ruff check` on both test files: clean. `ruff format --check` wanted one assert joined onto one line; `ruff format` fixed it.
- `factory.py check 662`: ended with `✔ Validation passed`. The rerun said "this code already passed an earlier check … nothing ran."
- `git grep -n "v4.4.0\|v6.8.0\|prune-cache" -- README.md docs`: no matches.
